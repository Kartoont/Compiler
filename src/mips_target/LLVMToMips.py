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
    Ensures all function definitions are preserved and fixes type mismatches in format strings.
    """
    with open(ll_file_path, 'r') as f:
        lines = f.readlines()

    # Identify different parts of the file
    prelude_lines = []     # Lines before any function definition
    function_defs = []     # All function definitions as (name, lines) tuples
    main_func = None       # The main function definition
    global_defs = []       # Global definitions
    metadata_lines = []    # Metadata lines at the end

    i = 0
    n = len(lines)
    in_function = False
    current_func_name = None
    current_func_lines = []

    # Dictionary to keep track of referenced format strings and their array sizes
    format_references = {}

    # First pass: Collect different parts of the file
    while i < n:
        line = lines[i]

        # Check for function start
        func_match = re.match(r'define\s+(?:dso_local\s+)?(\w+\s+@"?(\w+)"?\(.*?\))', line)
        if func_match and not in_function:
            in_function = True
            current_func_name = func_match.group(2)
            current_func_lines = [line]
            i += 1
            continue

        # Check for function end
        if in_function and line.strip() == '}':
            current_func_lines.append(line)
            if current_func_name == 'main':
                main_func = (current_func_name, current_func_lines)
            else:
                function_defs.append((current_func_name, current_func_lines))
            in_function = False
            current_func_name = None
            current_func_lines = []
            i += 1
            continue

        # Inside a function, collect lines and check for bitcast operations
        if in_function:
            current_func_lines.append(line)

            # Look for bitcast operations with array sizes to track format string references
            bitcast_match = re.search(r'bitcast\s*\[(\d+)\s*x\s*i8\]\*\s*@"(printf_fmt_\d+)"', line)
            if bitcast_match:
                size, name = bitcast_match.groups()
                format_references[name] = int(size)

            i += 1
            continue

        # Lines before any function definition
        if not function_defs and not main_func and not in_function:
            prelude_lines.append(line)
            i += 1
            continue

        # Global variables after function definitions
        global_match = re.match(r'@"(printf_fmt_\d+)"\s*=\s*private\s*constant\s*\[(\d+)\s*x\s*i8\]\s*c"([^"]*)"', line)
        if global_match:
            name, size, content = global_match.groups()
            # If this format string is referenced with a specific size, ensure they match
            if name in format_references and int(size) != format_references[name]:
                # Fix the mismatch directly
                fixed_line = line.replace(f'[{size} x i8]', f'[{format_references[name]} x i8]')
                global_defs.append(fixed_line)
            else:
                global_defs.append(line)
            i += 1
            continue

        # Check for metadata
        if line.strip().startswith('!'):
            metadata_lines.append(line)
            i += 1
            continue

        # Other global definitions
        global_defs.append(line)
        i += 1

    # Second pass: Check if we need to create any missing format strings
    all_func_code = ''.join([line for _, lines in function_defs for line in lines])
    if main_func:
        all_func_code += ''.join(main_func[1])

    for name, size in format_references.items():
        # Check if this format string is defined
        if not any(f'@"{name}"' in line for line in global_defs):
            # Create a reasonable default based on the name
            if 'printf_fmt' in name:
                # Provide a generic format string matching the size
                if size > 3:  # If larger than "%s\0"
                    format_str = '%s\\0A\\00'  # Default to %s with newline
                    # If size is much larger, use a generic string with specified size
                    if size > 10:
                        padding = 'x' * (size - 6)  # Account for %s\0A\00
                        format_str = f'%s{padding}\\0A\\00'
                else:
                    format_str = '\\0A\\00'  # Just newline

                global_defs.insert(0, f'@"{name}" = private constant [{size} x i8] c"{format_str}"\n')

    # Finally, reconstruct the file with main first, then other functions, then globals
    with open(ll_file_path, 'w') as f:
        # Write prelude
        f.writelines(prelude_lines)

        # Write main function if it exists
        if main_func:
            f.writelines(main_func[1])

        # Write all other functions
        for _, func_lines in function_defs:
            f.writelines(func_lines)

        # Write global definitions
        f.writelines(global_defs)

        # Write metadata lines
        f.writelines(metadata_lines)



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
