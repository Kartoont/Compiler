import argparse
import sys
from antlr4 import *

from src.antlr_files.GrammarLexer import GrammarLexer
from src.parser.CSTtoASTTransformer import *
from src.parser.AST import *
from src.llvm_target.LLVMCodeGenerator import LLVMCodeGenerator


def main():
    # Create argument parser
    parser = argparse.ArgumentParser(description='Compiler')
    parser.add_argument('--input', required=True, help='Input source file path')
    parser.add_argument('--render_ast', help='Render AST to a dot file')
    parser.add_argument('--render_symb', help='Render symbol table to a dot file')
    parser.add_argument('--target-llvm', help='Generate LLVM code')

    args = parser.parse_args()

    # Read input file
    input_file = args.input


    input_stream = FileStream(input_file)
    lexer = GrammarLexer(input_stream)
    stream = CommonTokenStream(lexer)
    parser = GrammarParser(stream)

    # print("Parser dir:\n ", dir(parser))
    tree = parser.start()
    if parser.getNumberOfSyntaxErrors() > 0:
        print("Syntax errors found.")
    else:
        CST = tree.toStringTree(recog=parser)
        print("Tree: ", CST)

        # CST -> AST conversie
        transformer = CSTtoASTTransformer()
        ast = transformer.transform(tree, True)

        # Generate AST dot file if requested
        if args.render_ast:
            output_dot = args.render_ast
            astVisitor = ASTVisitor(ast)
            astVisitor.toDot(output_dot)
            print(f"AST exported to {output_dot}")

        if args.target_llvm:
            # AST -> LLVM conversion
            output_file = args.target_llvm
            llvm_code_generator = LLVMCodeGenerator(ast, output_file)
            llvm_code_generator.generate()
            print(f"LLVM code exported to {output_file}")



if __name__ == '__main__':
    main()
