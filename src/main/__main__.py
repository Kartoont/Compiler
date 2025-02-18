import sys
from antlr4 import *
from src.antlr_files.Assignment1Lexer import Assignment1Lexer
from src.antlr_files.Assignment1Parser import Assignment1Parser
from src.antlr_files.VisitorInterp import VisitorInterpreter
from src.antlr_files.ListenerInterp import ListenerInterpreter
from src.main.CSTtoASTTransformer import *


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
        ast = transformer.transform(tree, True)
        ast.saveDot('ast.dot')
        print("AST exported to ast.dot")


if __name__ == '__main__':
    main(sys.argv)
