import argparse
import sys
from antlr4 import *

from src.antlr_files.GrammarLexer import GrammarLexer
from src.parser.CSTtoASTTransformer import *
from src.parser.AST import *
from src.llvm_target.LLVMCodeGenerator import LLVMCodeGenerator
from src.parser.SymbolTableVisitor import SymbolTableVisitor


def main():
    # Create argument parser
    parser = argparse.ArgumentParser(description='Compiler')
    parser.add_argument('--input', help='Input source file path')
    parser.add_argument('--test', action='store_true', help='Run all test_files/test_files.txt tests using pytest')
    parser.add_argument('--render_ast', help='Render AST to a dot file')
    parser.add_argument('--render_symb', help='Render symbol table to a dot file')
    parser.add_argument('--target_llvm', help='Generate LLVM code')
    parser.add_argument('--folding', action='store_true', help='Enable constant folding')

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
        ast = transformer.transform(tree, args.folding)
        # except Exception as e:
        #     print("\033[91mError during AST transformation:\033[0m", e)
        #     sys.exit(1)

        # Generate AST dot file if requested
        if args.render_ast:
            ast_output_dot = args.render_ast
            astVisitor = ASTVisitor(ast)
            astVisitor.ASTtoDot(ast_output_dot)
            print(f"AST exported to {ast_output_dot}")

        if args.render_symb:
            symb_table = transformer.symbol_tables
            symb_table_visitor = SymbolTableVisitor(symb_table)

            symb_output_dot = args.render_symb

            symb_table_visitor.SymbolTableToDot(symb_output_dot)

            print(f"Symbol table exported to {symb_output_dot}")

        if args.target_llvm:
            # AST -> LLVM conversion
            output_file = args.target_llvm
            llvm_code_generator = LLVMCodeGenerator(ast, output_file, input_file)
            llvm_code_generator.generate()
            print(f"LLVM code exported to {output_file}")


if __name__ == '__main__':
    main()
