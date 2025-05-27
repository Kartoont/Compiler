import os
import subprocess
import tempfile
from pathlib import Path
from .fix_mips_file_with_regex import fix_content


class LLVMToMips:
    def __init__(self, llvm_file, output_file):
        self.llvm_file = llvm_file
        self.output_file = output_file

    def convert(self):
        """
        Convert LLVM IR to MIPS assembly using llc
        """
        try:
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
