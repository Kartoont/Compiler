import os
import subprocess
import tempfile
from pathlib import Path
from .fix_mips_file_with_regex import fix_content


def reorder_main_first_in_ll_file(ll_file_path):
    """
    Reorder the function definitions in the LLVM IR file so that 'main' is defined first.
    """
    with open(ll_file_path, 'r') as f:
        lines = f.readlines()

    # Find all function definitions and non-function lines
    func_defs = []
    current_func = []
    in_func = False
    main_func = []
    other_funcs = []
    non_func_lines = []
    i = 0
    n = len(lines)
    # Collect non-function lines before the first function
    while i < n and not lines[i].strip().startswith('define'):
        non_func_lines.append(lines[i])
        i += 1
    # Collect function definitions
    while i < n:
        if lines[i].strip().startswith('define'):
            current_func = [lines[i]]
            i += 1
            while i < n:
                current_func.append(lines[i])
                if lines[i].strip() == '}':
                    break
                i += 1
            func_defs.append(current_func)
        i += 1
    # Collect non-function lines after the last function
    while i < n:
        non_func_lines.append(lines[i])
        i += 1

    # Separate main and other functions
    for func in func_defs:
        if func and 'main' in func[0]:
            main_func = func
        else:
            other_funcs.append(func)

    # Write everything back: non-function lines, then main, then others, then metadata
    with open(ll_file_path, 'w') as f:
        f.writelines(non_func_lines)
        if main_func:
            f.writelines(main_func)
        for func in other_funcs:
            f.writelines(func)


class LLVMToMips:
    def __init__(self, llvm_file, output_file):
        self.llvm_file = llvm_file
        self.output_file = output_file

    def convert(self):
        """
        Convert LLVM IR to MIPS assembly using llc
        """
        try:
            # Reorder main function first in the LLVM IR file
            reorder_main_first_in_ll_file(self.llvm_file)

            # Create a temporary file for the intermediate .s file
            with tempfile.NamedTemporaryFile(suffix='.s', delete=False) as temp_file:
                temp_s_file = temp_file.name

            # Use llc to convert LLVM IR to MIPS assembly
            llc_cmd = [
                'llc',
                '-march=mips',  # Target MIPS architecture
                '-mattr=+mips32r2',  # Use MIPS32r2 instruction set
                '-relocation-model=static',  # Static relocation model
                '-filetype=asm',  # Output assembly
                self.llvm_file,  # Input LLVM IR file
                '-o', temp_s_file  # Output assembly file
            ]

            # Run llc command
            subprocess.run(llc_cmd, check=True)

            # Read the generated assembly
            with open(temp_s_file, 'r') as f:
                mips_code = f.read()

            # Write to the final output file
            output_path = Path(self.output_file)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            with open(output_path, 'w') as f:
                f.write(mips_code)

            # Clean up temporary file
            os.unlink(temp_s_file)

            # Edit the output file with regex replacements
            with open(output_path, 'r') as f:
                content = f.read()
                content = fix_content(content)

            with open(output_path, 'w') as f:
                f.write(content)

            return True

        except subprocess.CalledProcessError as e:
            print(f"Error during LLVM to MIPS conversion: {e}")
            return False
        except Exception as e:
            print(f"Unexpected error during conversion: {e}")
            return False

def convert_llvm_to_mips(llvm_file, output_file):
    """
    Helper function to convert LLVM IR to MIPS assembly
    """
    converter = LLVMToMips(llvm_file, output_file)
    return converter.convert()
