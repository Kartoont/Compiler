import sys
from antlr4 import *
from antlr4.tree.Tree import TerminalNodeImpl

from src.antlr_files.Assignment1Lexer import Assignment1Lexer
from src.antlr_files.ListenerInterp import ListenerInterpreter
from src.main.CSTtoASTTransformer import *
from src.main.AST import *
from src.main.CF import *


def main(argv):
    input_stream = FileStream(argv[1])
    lexer = Assignment1Lexer(input_stream)
    stream = CommonTokenStream(lexer)
    parser = Assignment1Parser(stream)

    # print("Parser dir:\n ", dir(parser))
    tree = parser.start()
    if parser.getNumberOfSyntaxErrors() > 0:
        print("Syntax errors found.")
    else:
        CST = tree.toStringTree(recog=parser)
        print("Tree: ", CST)

        # Visitor
        vinterp = VisitorInterpreter()
        result = vinterp.visit(tree)
        print("Visitor Result: ", result)


        # Listener
        linterp = ListenerInterpreter()
        walker = ParseTreeWalker()
        walker.walk(linterp, tree)

        # CST -> AST conversie
        transformer = CSTtoASTTransformer()
        for i in range(len(tree.children)):
            if type(tree.children[i]) is not TerminalNodeImpl:
                ast = transformer.transform(tree.children[i],True)
                # optimize_ast(ast, enable_constant_folding=False)
                astVisitor = ASTVisitor(ast)
                astVisitor.toDot(f"ast{i}.dot")
                print(f"AST exported to ast{i}.dot")


if __name__ == '__main__':
    main(sys.argv)
