import sys
from antlr4 import *

from src.antlr_files.GrammarLexer import GrammarLexer
from src.parser.CSTtoASTTransformer import *
from src.parser.AST import *
from src.llvm_target.LLVMCodeGenerator import LLVMCodeGenerator


def main(argv):
    input_stream = FileStream(argv[1])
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

        astVisitor = ASTVisitor(ast)
        astVisitor.toDot("ast-" + argv[1].split('/')[-1].split('.')[0] + ".dot")
        print(f"AST exported to ast-{argv[1].split('/')[-1].split('.')[0]}.dot")

        # AST -> LLVM conversie
        llvm_file_name = argv[1].split('/')[-1].split('.')[0] + ".ll"

        llvm_generator = LLVMCodeGenerator(ast, llvm_file_name)
        llvm_generator.generate()
        print(f"LLVM code exported to {argv[1].split('/')[-1].split('.')[0]}.ll")



if __name__ == '__main__':
    main(sys.argv)
