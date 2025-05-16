import os
import sys
from pathlib import Path
from LLVMToMips import convert_llvm_to_mips

def main():
    # Get the input LLVM file from command line argument
    if len(sys.argv) != 2:
        print("Usage: python convert_llvm_to_mips.py <llvm_file>")
        sys.exit(1)

    llvm_file = sys.argv[1]
    
    # Create output filename by replacing .ll with .s
    output_file = llvm_file.replace('LLVM_files', 'mips_files').replace('.ll', '.s')
    
    # Convert LLVM to MIPS
    success = convert_llvm_to_mips(llvm_file, output_file)
    
    if success:
        print(f"Successfully converted {llvm_file} to {output_file}")
    else:
        print("Conversion failed")
        sys.exit(1)

if __name__ == "__main__":
    main() 