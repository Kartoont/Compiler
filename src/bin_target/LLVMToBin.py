import subprocess
from pathlib import Path

class LLVMToBin:
    def __init__(self, llvm_file, output_file):
        self.llvm_file = llvm_file
        self.output_file = output_file

    def convert(self):
        """
        Convert LLVM IR to a native object file (binary) using clang
        """
        try:
            # Convert LLVM IR directly to native executable binary using clang
            clang_cmd = ['clang', self.llvm_file, '-o', self.output_file]
            subprocess.run(clang_cmd, check=True)
            return True

        except subprocess.CalledProcessError as e:
            print(f"Error during LLVM to binary conversion: {e}")
            return False
        except Exception as e:
            print(f"Unexpected error during conversion: {e}")
            return False

def convert_llvm_to_bin(llvm_file, output_file):
    """
    Helper function to convert LLVM IR to a binary object file
    """
    converter = LLVMToBin(llvm_file, output_file)
    return converter.convert()
