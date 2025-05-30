import argparse
import sys
import os
from antlr4 import *

from src.antlr_files.GrammarLexer import GrammarLexer
from src.parser.CSTtoASTTransformer import *
from src.parser.AST import *
from src.llvm_target.LLVMCodeGenerator import LLVMCodeGenerator
from src.parser.SymbolTableVisitor import SymbolTableVisitor
from src.mips_target.LLVMToMips import convert_llvm_to_mips
from src.bin_target.LLVMToBin import convert_llvm_to_bin



def get_output_path(output_file, target_type, args):
    """
    Convert a simple output filename to a full path in the appropriate directory
    target_type can be 'llvm', 'mips', 'bin', 'ast', or 'symb'
    """
    # If auto_save is enabled, use the path as-is (it should already be a full path)
    if args.auto_save:
        return output_file

    # Get the base filename without extension
    base_name = os.path.splitext(output_file)[0]

    # Determine the output directory and extension based on target type
    if target_type == 'llvm':
        output_dir = 'output_files/LLVM_files'
        extension = '.ll'
    elif target_type == 'bin':
        output_dir = 'output_files/bin_files'
        extension = ''
    elif target_type == 'mips':
        output_dir = 'output_files/mips_files'
        extension = '.s'
    elif target_type == 'ast':
        output_dir = 'output_files/ast_files'
        extension = '.dot'
    elif target_type == 'symb':
        output_dir = 'output_files/SymbolTable'
        extension = '.dot'
    else:
        output_dir = 'output_files'
        extension = os.path.splitext(output_file)[1]

    # Create the directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    # Return the full path
    return os.path.join(output_dir, base_name + extension)


def main():
    # Create argument parser
    parser = argparse.ArgumentParser(description='Compiler')
    parser.add_argument('--input', help='Input source file path')
    parser.add_argument('--test', action='store_true', help='Run all test_files/test_files.txt tests using pytest')
    parser.add_argument('--render_ast', help='Render AST to a dot file')
    parser.add_argument('--render_symb', help='Render symbol table to a dot file')
    parser.add_argument('--target_llvm', help='Generate LLVM code')
    parser.add_argument('--target_mips', help='Generate MIPS assembly code')
    parser.add_argument('--folding', action='store_true', help='Enable constant folding')
    parser.add_argument('--target_bin', help='Generate binary code')
    parser.add_argument('--auto_save', action='store_true', help='Saves output as file, output files will not be saved automatically')

    args = parser.parse_args()

    #dit is een test

    if args.test:
        import subprocess
        result = subprocess.run(['pytest', 'test_files/test_compiler.py'])
        sys.exit(result.returncode)

    if not args.input:
        parser.error("Het argument --input is vereist als --test niet wordt gebruikt.")

    # Read input file
    input_file = args.input

    input_stream = FileStream(input_file, encoding='utf-8')
    lexer = GrammarLexer(input_stream)
    stream = CommonTokenStream(lexer)
    parser = GrammarParser(stream)

    # print("Parser dir:\n ", dir(parser))
    tree = parser.start()
    if parser.getNumberOfSyntaxErrors() > 0:
        print("Syntax errors found.")
        sys.exit(1)
    else:
        CST = tree.toStringTree(recog=parser)
        print("Tree: ", CST)

        # CST -> AST conversie
        transformer = CSTtoASTTransformer()
        #try:
        ast = transformer.transform(tree, args.folding)
        #except Exception as e:
        #    print(f"Error during AST transformation: {e}")
        #    sys.exit(1)

        # Generate AST dot file if requested
        if args.render_ast:
            ast_output_dot = get_output_path(args.render_ast, 'ast', args)
            astVisitor = ASTVisitor(ast)
            astVisitor.ASTtoDot(ast_output_dot)
            print(f"AST exported to {ast_output_dot}")

        if args.render_symb:
            symb_table = transformer.symbol_tables
            symb_table_visitor = SymbolTableVisitor(symb_table)

            symb_output_dot = get_output_path(args.render_symb, 'symb', args)

            symb_table_visitor.SymbolTableToDot(symb_output_dot)

            print(f"Symbol table exported to {symb_output_dot}")

        # Handle LLVM and MIPS generation
        llvm_output = None
        if args.target_llvm:
            llvm_output = get_output_path(args.target_llvm, 'llvm', args)
        elif args.target_mips:
            # If only MIPS is requested, generate LLVM to a temporary file
            llvm_output = get_output_path(args.target_mips, 'llvm', args)

        if llvm_output:
            # AST -> LLVM conversion
            llvm_code_generator = LLVMCodeGenerator(ast, llvm_output, input_file)
            llvm_code_generator.generate()
            print(f"LLVM code exported to {llvm_output}")

            # If MIPS is requested, convert LLVM to MIPS
            if args.target_mips:
                mips_output = get_output_path(args.target_mips, 'mips', args)
                success = convert_llvm_to_mips(llvm_output, mips_output)
                if success:
                    print(f"MIPS assembly exported to {mips_output}")
                else:
                    print("Failed to generate MIPS assembly")
                    sys.exit(1)

            if args.target_bin:
                bin_output = get_output_path(args.target_bin, 'bin', args)
                success = convert_llvm_to_bin(llvm_output, bin_output)
                if success:
                    print(f"Binary exported to {bin_output}")
                else:
                    print("Failed to generate binary")
                    sys.exit(1)


if __name__ == '__main__':
    main()
