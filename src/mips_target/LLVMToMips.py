import os
import subprocess
import tempfile
import re
from pathlib import Path
from .fix_mips_file_with_regex import fix_content


def reorder_main_first_in_ll_file(ll_file_path):
    """
    Reorder the function definitions in the LLVM IR file so that 'main' is defined first,
    while preserving global constants and metadata at the end of the file.
    """
    with open(ll_file_path, 'r') as f:
        lines = f.readlines()

    func_defs = []
    current_func = []
    main_func = []
    other_funcs = []
    non_func_lines = []
    i = 0
    n = len(lines)

    # Collect all printf format string definitions that exist in the file
    printf_fmt_defs = {}
    for line in lines:
        # Match lines like @"printf_fmt_5" = private constant [4 x i8] c"%d\0A\00"
        match = re.search(r'@"(printf_fmt_\d+)"\s*=\s*private\s+constant\s+(\[[^\]]+\].*)', line)
        if match:
            fmt_name = match.group(1)
            fmt_content = match.group(2)
            printf_fmt_defs[fmt_name] = fmt_content.strip()

    # Collect non-function lines before the first function
    while i < n and not lines[i].strip().startswith('define'):
        non_func_lines.append(lines[i])
        i += 1

    # Collect function definitions and track where the last function ends
    last_func_end = i
    while i < n:
        if lines[i].strip().startswith('define'):
            current_func = [lines[i]]
            i += 1
            while i < n:
                current_func.append(lines[i])
                if lines[i].strip() == '}':
                    i += 1
                    break
                i += 1
            func_defs.append(current_func)
            last_func_end = i
        else:
            i += 1

    # All lines after the last function definition are end_lines
    end_lines = lines[last_func_end:]

    # Separate main and other functions
    for func in func_defs:
        if func and 'main' in func[0]:
            main_func = func
        else:
            other_funcs.append(func)

    # Ensure that the LLVM IR contains a declaration for @puts
    if not any(re.search(r'@puts', line) and line.strip().startswith('declare')
               for line in non_func_lines):
        for idx in range(len(non_func_lines) - 1, -1, -1):
            if non_func_lines[idx].strip().startswith('declare'):
                non_func_lines.insert(idx + 1, 'declare i32 @puts(i8*)\n')
                break
        else:
            non_func_lines.append('declare i32 @puts(i8*)\n')

    # Find all printf format string references in function code
    all_fmt_refs = set()
    all_funcs = main_func + [func for other_func in other_funcs for func in other_func]
    for line in all_funcs:
        fmt_refs = re.findall(r'@"(printf_fmt_\d+)"', line)
        all_fmt_refs.update(fmt_refs)

    # Add missing printf format string definitions at the end of the file
    # Base definitions for common formats if not found
    basic_fmt_defs = {
        'printf_fmt_0': '[3 x i8] c"%s\\00"',
        'printf_fmt_1': '[2 x i8] c"\\0A\\00"',
        'printf_fmt_5': '[4 x i8] c"%d\\0A\\00"'
    }

    # Make sure all referenced format strings are defined
    for fmt_name in all_fmt_refs:
        if fmt_name not in printf_fmt_defs:
            # If we have a default definition, use it
            if fmt_name in basic_fmt_defs:
                printf_fmt_defs[fmt_name] = basic_fmt_defs[fmt_name]
            # Otherwise create a generic one
            else:
                # Default to %d\n format for unknown format strings
                printf_fmt_defs[fmt_name] = '[4 x i8] c"%d\\0A\\00"'

    # Add all format string definitions to the end of the file
    for fmt_name, fmt_content in printf_fmt_defs.items():
        # Check if this format is already defined in end_lines
        if not any(re.search(f'@"{fmt_name}"\\s*=', line) for line in end_lines):
            end_lines.insert(0, f'@"{fmt_name}" = private constant {fmt_content}\n')

    # Write everything back: non-function lines, then main, then others, then end lines
    with open(ll_file_path, 'w') as f:
        f.writelines(non_func_lines)
        if main_func:
            f.writelines(main_func)
        for func in other_funcs:
            f.writelines(func)
        f.writelines(end_lines)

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

            # Write the unmodified MIPS assembly to the normal output file
            normal_output_path = Path(self.output_file)
            normal_output_path.parent.mkdir(parents=True, exist_ok=True)
            with open(normal_output_path, 'w') as f:
                f.write(mips_code)

            # Clean up temporary file
            os.unlink(temp_s_file)

            # Generate fixed content and write to a separate fixed output file
            fixed_content = fix_content(mips_code)
            fixed_output_path = normal_output_path.with_name(
                normal_output_path.stem + '_fixed' + normal_output_path.suffix
            )
            with open(fixed_output_path, 'w') as f:
                f.write(fixed_content)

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
