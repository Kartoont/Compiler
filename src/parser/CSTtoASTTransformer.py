from src.antlr_files.GrammarParser import GrammarParser
from src.antlr_files.GrammarVisitor import GrammarVisitor
from src.parser.TreeNode import *
from src.parser.AST import AST


class SymbolTable:
    def __init__(self, function_name):
        self.function_name = function_name
        self.symbols = {}
        self.constants = {}

    def define_symbol(self, var_name, var_type, line, pos):
        if self.is_defined(var_name):
            print(f"[ Error ] line {line}, position {pos}: "
                  f"redefinition of existing variable '{var_name}' in function '{self.function_name}'")
        self.symbols[var_name] = var_type

    def is_defined(self, var_name):
        return var_name in self.symbols

    def __repr__(self):
        return f"SymbolTable({self.function_name}): {self.symbols}"

    def define_constant(self, name, value):

        if name in self.constants:
            print(f"[Warning] Constant {name} is already defined, overwriting.")

        self.constants[name] = value

    def get_constant(self, name):

        if name in self.constants:

            return self.constants[name]

        else:

            print(f"[Warning] Constant '{name}' not found in the symbol table.")

            return None


class CSTtoASTTransformer(GrammarVisitor):  # new Visitor
    def __init__(self):
        self.ast = None
        self.folding = None

        # Eén symbol table per functie
        self.symbol_tables = {}
        self.current_function = None

        # Let op: ranks voor char/int/float.
        # Voor pointers moeten we apart iets doen.
        self.type_ranks = {
            'char': 0,
            'int': 1,
            'float': 2
        }

    def transform(self, tree, folding=False):
        self.folding = folding

        ast = TreeNode()
        ast.value = "Program"
        result = self.visit(tree)
        [ast.append_child(child) for child in result]
        self.ast = AST(ast)

        # Toon de symbooltabellen als debug
        for func, table in self.symbol_tables.items():
            print(f"Symbol Table for function '{func}': {table}")

        return self.ast

    def visitStart(self, ctx: GrammarParser.StartContext):
        # Voorbeeld: we noemen de main function "main" en maken een symbol table aan.
        self.current_function = "main"
        self.symbol_tables[self.current_function] = SymbolTable(self.current_function)

        result = self.visit(ctx.mainFunction())
        return result

    def visitMainFunction(self, ctx: GrammarParser.MainFunctionContext):
        statements = []
        for statement in ctx.statement():
            statements.append(self.visit(statement))
        return statements

    def visitStandaloneComment(self, ctx: GrammarParser.StandaloneCommentContext):
        return CommentNode(ctx.getText(), is_standalone=True)

    def visitInitializer(self, ctx:GrammarParser.InitializerContext):
        return ArrayNode(ctx.getText())

    def visitInlineComment(self, ctx: GrammarParser.InlineCommentContext):
        return CommentNode(ctx.getText(), is_standalone=False)

    def visitLiteralSupport(self, ctx: GrammarParser.LiteralSupportContext):
        node = LiteralNode(ctx.getText())
        t = self.infer_type(node)

        if isinstance(node.value, int):
            if t == 'float':
                node.value = float(node.value)
            elif t == 'char':
                node.value = chr(node.value)
        elif isinstance(node.value, float):
            if t == 'int':
                node.value = int(node.value)
            elif t == 'char':
                node.value = chr(int(node.value))
        elif isinstance(node.value, str):
            if t == 'int':
                node.value = int(node.value)
            elif t == 'float':
                node.value = float(node.value)
            elif t == 'char':
                node.value = node.value

        if isinstance(node, ConstNode):
            self.symbol_tables[self.current_function].define_constant(ctx.getText(), node.value)

        return node

    def visitStatement(self, ctx: GrammarParser.StatementContext):
        statement_node = self.visit(ctx.getChild(0))

        for i in range(1, ctx.getChildCount()):
            if isinstance(ctx.getChild(i), GrammarParser.InlineCommentContext):
                statement_node.append_child(self.visit(ctx.getChild(i)))
        return statement_node

    def visitAddressOf(self, ctx: GrammarParser.AddressOfContext):
        varNode = IdentifierNode(ctx.ID().getText())
        return AddressOfNode(varNode)

    def visitDerefenceOf(self, ctx: GrammarParser.DerefenceOfContext):
        varNode = IdentifierNode(ctx.ID().getText())

        self.check_identifier_defined(varNode, ctx.start.line, ctx.start.column)

        if not self.symbol_tables[self.current_function].symbols[varNode.value].endswith("*"):
            print(f"[ Error ] line {ctx.start.line}, position {ctx.start.column}: "
                  f"variable '{varNode.value}' is not a pointer")
            raise Exception("Dereferencing non-pointer variable")

        return DereferenceOfNode(varNode)

    def visitAddSub(self, ctx: GrammarParser.AddSubContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            left, right = self.process_cast_and_fold(left, right)

            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                operator = ctx.getChild(1).getText()
                if operator == '+':
                    node = LiteralNode(left.value + right.value)
                elif operator == '-':
                    node = LiteralNode(left.value - right.value)

        if node is None:
            node = AddSubNode(ctx.getChild(1).getText(), left, right)
        return node

    def visitMulDiv(self, ctx: GrammarParser.MulDivContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            left, right = self.process_cast_and_fold(left, right)

            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                operator = ctx.getChild(1).getText()
                if operator == '*':
                    node = LiteralNode(left.value * right.value)
                elif operator == '%':
                    node = LiteralNode(left.value % right.value)
                elif operator == '/':
                    if right.value != 0:
                        # In Python is '/' floatdeling, '//' integerdeling
                        node = LiteralNode(left.value // right.value)
                    else:
                        line = ctx.start.line
                        pos = ctx.start.column
                        print(f"[ Error ] line {line}, position {pos}: division by zero not allowed.")
                        raise Exception("Division by zero")
        if node is None:
            node = MulDivNode(ctx.getChild(1).getText(), left, right)
        return node

    def visitParens(self, ctx: GrammarParser.ParensContext):
        child = self.visit(ctx.expr())
        node = None
        if self.folding:
            (child,) = self.process_cast_and_fold(child)

            node = child
        if node is None:
            node = ParensNode(child)
        self.ast = node
        return node

    def visitUnary(self, ctx: GrammarParser.UnaryContext):
        child = self.visit(ctx.expr())
        node = None
        if self.folding:
            (child,) = self.process_cast_and_fold(child)

            if isinstance(child, LiteralNode):
                if ctx.getChild(0).getText() == '-':
                    node = LiteralNode(-child.value)
                elif ctx.getChild(0).getText() == '~':
                    node = LiteralNode(~child.value)
                elif ctx.getChild(0).getText() == '!':
                    node = LiteralNode(not child.value)
                else:
                    node = child
        if node is None:
            if isinstance(child, LiteralNode):
                if ctx.getChild(0).getText() == '-':
                    node = UnaryNode("-", child)
                elif ctx.getChild(0).getText() == '~':
                    node = UnaryNode("~", child)
                elif ctx.getChild(0).getText() == '!':
                    node = UnaryNode("!", child)
                else:
                    node = UnaryNode("+", child)
        return node

    def visitPower(self, ctx: GrammarParser.PowerContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            left, right = self.process_cast_and_fold(left, right)

            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                node = LiteralNode(left.value ** right.value)
        if node is None:
            node = PowerNode(ctx.getChild(1).getText(), left, right)
        return node

    def visitRelational(self, ctx: GrammarParser.RelationalContext):
        left = self.visit(ctx.getChild(0))
        right = self.visit(ctx.getChild(2))

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            left, right = self.process_cast_and_fold(left, right)

            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                operator = ctx.getChild(1).getText()
                if operator == '<':
                    node = LiteralNode(left.value < right.value)
                elif operator == '>':
                    node = LiteralNode(left.value > right.value)
                elif operator == '<=':
                    node = LiteralNode(left.value <= right.value)
                elif operator == '>=':
                    node = LiteralNode(left.value >= right.value)
                elif operator == '==':
                    node = LiteralNode(left.value == right.value)
                elif operator == '!=':
                    node = LiteralNode(left.value != right.value)
        if node is None:
            node = RelationalNode(ctx.getChild(1).getText(), left, right)
        return node

    def visitAndOr(self, ctx: GrammarParser.AndOrContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            left, right = self.process_cast_and_fold(left, right)

            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                operator = ctx.getChild(1).getText()
                if operator == "&&":
                    node = LiteralNode(True if left.value and right.value else False)
                elif operator == "||":
                    node = LiteralNode(True if left.value or right.value else False)
        if node is None:
            node = AndOrNode(ctx.getChild(1).getText(), left, right)
        return node

    def visitShift(self, ctx: GrammarParser.ShiftContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            left, right = self.process_cast_and_fold(left, right)

            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                operator = ctx.getChild(1).getText()
                if operator == '<<':
                    node = LiteralNode(left.value << right.value)
                elif operator == '>>':
                    node = LiteralNode(left.value >> right.value)
        if node is None:
            node = ShiftNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitBitwise(self, ctx: GrammarParser.BitwiseContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            left, right = self.process_cast_and_fold(left, right)

            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                operator = ctx.getChild(1).getText()
                if operator == '&':
                    node = LiteralNode(left.value & right.value)
                elif operator == '|':
                    node = LiteralNode(left.value | right.value)
                elif operator == '^':
                    node = LiteralNode(left.value ^ right.value)
        if node is None:
            node = BitwiseNode(ctx.getChild(1).getText(), left, right)
        self.ast = node
        return node

    def visitSimpleAssignment(self, ctx: GrammarParser.SimpleAssignmentContext):
        line = ctx.start.line
        pos = ctx.start.column
        identifier = IdentifierNode(ctx.ID().getText())

        # Check of variabele bestaat en niet const is
        self.check_identifier_defined(identifier, line, pos)

        expression = self.visit(ctx.expr())

        # Check type-compatibiliteit (inclusief pointer-check)
        var_type = self.get_symbol_type_for_id(identifier.value)
        expr_type = self.infer_type(expression)

        # Roep een extra check-functie aan voor pointerlevels:
        self.check_pointer_compatibility(var_type, expr_type, line, pos)

        # Kleinere/grotere type-cast (int->float, float->int, etc.)
        if var_type and expr_type and not ('*' in var_type or '*' in expr_type):
            if self.type_ranks[expr_type] < self.type_ranks[var_type]:
                expression = CastNode(TypeNode(var_type), expression)
            elif self.type_ranks[expr_type] > self.type_ranks[var_type]:
                expression = CastNode(TypeNode(var_type), expression)

        return SimpleAssignmentNode(identifier, expression)

    def visitDereferenceAssignment(self, ctx: GrammarParser.DereferenceAssignmentContext):
        line = ctx.start.line
        pos = ctx.start.column
        identifier = IdentifierNode(ctx.ID().getText())

        # Check if the variable is defined
        self.check_identifier_defined(identifier, line, pos)

        # Verify it's a pointer type
        var_type = self.get_symbol_type_for_id(identifier.value)
        if not var_type.endswith('*'):
            print(f"[ Error ] line {line}, position {pos}: "
                  f"variable '{identifier.value}' is not a pointer")
            raise Exception("Dereferencing non-pointer variable")

        # Get the base type (remove the '*')
        pointed_type = var_type[:-1].strip()

        # Check if the pointed type is constant
        if "const" in pointed_type:
            print(f"[ Error ] line {line}, position {pos}: "
                  f"assignment to read-only location '*{identifier.value}'")
            raise Exception("Assignment to read-only location")

        # Create the dereference node
        starNode = DereferenceOfNode(identifier)

        # Process the expression on the right side
        expression = self.visit(ctx.expr())

        # Check type compatibility
        expr_type = self.infer_type(expression)
        if expr_type:
            # Handle type compatibility (enkel basistypen 'char','int','float')
            if pointed_type in self.type_ranks and expr_type in self.type_ranks:
                if self.type_ranks[expr_type] != self.type_ranks[pointed_type]:
                    # Need to cast
                    expression = CastNode(TypeNode(pointed_type), expression)
            else:
                # Voor pointertypes o.i.d. -> als mismatch, raise error
                base_expr, pl_expr = self.split_base_and_pointerlevel(expr_type)
                base_pointed, pl_pointed = self.split_base_and_pointerlevel(pointed_type)
                if base_expr != base_pointed or pl_expr != pl_pointed:
                    print(f"[ Error ] line {line}, position {pos}: "
                          f"type mismatch in assignment to dereferenced pointer: "
                          f"cannot assign '{expr_type}' to '{pointed_type}'")
                    raise Exception("Type mismatch in dereference assignment")

        return DereferenceAssignmentNode(starNode, expression)

    def visitIdentifier(self, ctx: GrammarParser.IdentifierContext):
        return IdentifierNode(ctx.getText())

    def visitPrefixIncDec(self, ctx: GrammarParser.PrefixIncDecContext):
        line = ctx.start.line
        pos = ctx.start.column
        identifier = IdentifierNode(ctx.ID().getText())

        # Voor de zekerheid ook checken of hij gedeclareerd is
        self.check_identifier_defined(identifier, line, pos)

        return PrefixIncDecNode(ctx.getChild(0).getText(), identifier)

    def visitPostfixIncDec(self, ctx: GrammarParser.PostfixIncDecContext):
        line = ctx.start.line
        pos = ctx.start.column
        identifier = IdentifierNode(ctx.ID().getText())

        self.check_identifier_defined(identifier, line, pos)

        return PostfixIncDecNode(ctx.getChild(1).getText(), identifier)

    def visitDefinition(self, ctx: GrammarParser.DeclarationContext):
        # decNode = DeclarationNode(type_node, id_node)
        decNode = self.visit(ctx.getChild(0))  # e.g. "int d"
        exprNode = self.visit(ctx.getChild(2))  # b.v. "10", "d", of een uitdrukking

        line = ctx.start.line
        pos = ctx.start.column

        # Als de exprNode een identifier is, check of die gedefinieerd is
        if isinstance(exprNode, IdentifierNode):
            self.check_identifier_defined(exprNode, line, pos)

        declared_type = decNode.type.value
        if declared_type.startswith("const "):
            declared_type = declared_type.replace("const ", "")

            # Store the constant in the symbol table

            if self.current_function is not None:
                # Assuming exprNode is a LiteralNode or has a value that can be stored as a constant

                constant_value = exprNode.value

                st = self.symbol_tables[self.current_function]

                st.define_constant(decNode.identifier.value, constant_value)  # Add constant to symbol table

        expr_type = self.infer_type(exprNode)

        # Check op pointer-compatibiliteit (bv. int** vs &p)
        self.check_pointer_compatibility(declared_type, expr_type, line, pos)

        # Zo niet-pointer, voer int-float-char promoties/casts uit
        if declared_type and expr_type and not ('*' in declared_type or '*' in expr_type):
            declared_rank = self.type_ranks[declared_type]
            expr_rank = self.type_ranks[expr_type]
            if expr_rank < declared_rank:
                exprNode = CastNode(TypeNode(declared_type), exprNode)
            elif expr_rank > declared_rank:
                exprNode = CastNode(TypeNode(declared_type), exprNode)

        if self.folding:
            if isinstance(exprNode, CastNode):
                exprNode = self.cast_to_literal(exprNode)

        # Nieuw DefinitionNode
        return DefinitionNode(decNode, exprNode)

    def visitDeclaration(self, ctx: GrammarParser.DeclarationContext):
        line = ctx.start.line
        pos = ctx.start.column

        if ctx.getChild(0).getText() == 'const':
            type_node = self.visit(ctx.getChild(1))
            type_node.value = 'const ' + type_node.value
            id_node = self.visitConst(ctx.getChild(2))
        elif ctx.getChild(2).getText() == '[':
            array_node = self.visit(ctx.getChild(3))
            type_node = self.visit(ctx.getChild(0))
            type_node.value += '[' + str(array_node.value) + ']'
            id_node = IdentifierNode(ctx.ID().getText())
        else:
            id_node = IdentifierNode(ctx.ID().getText())
            type_node = self.visit(ctx.getChild(0))

        if self.current_function is not None and (
                isinstance(id_node, IdentifierNode) or isinstance(id_node, ConstNode)
        ):
            st = self.symbol_tables[self.current_function]
            st.define_symbol(id_node.value, type_node.value, line, pos)
        else:
            self.check_identifier_defined(id_node, line, pos)

        return DeclarationNode(type_node, id_node)

    def visitType(self, ctx: GrammarParser.TypeContext):
        return TypeNode(ctx.getText())

    def visitConst(self, ctx: GrammarParser.ConstContext):
        return ConstNode(ctx.getText())

    def visitArray(self, ctx: GrammarParser.LiteralSupportContext):
        return ArrayNode(ctx.getText())

    def visitCast(self, ctx: GrammarParser.CastContext):
        child = self.visit(ctx.expr())
        type_node = self.visit(ctx.type_())
        return CastNode(type_node, child)

    # ------------------------------------------------
    # Helper-functies
    # ------------------------------------------------

    def check_identifier_defined(self, identifier_node, line, pos):
        """
        Checkt of de variabele al gedefinieerd is in de huidige functie.
        Checkt ook of het geen 'const' is bij assignment.
        """
        if self.current_function is not None:
            st = self.symbol_tables[self.current_function]
            var_name = identifier_node.value
            if not st.is_defined(var_name):
                print(f"[ Error ] line {line}, position {pos}: "
                      f"use of undefined variable '{var_name}' in function '{self.current_function}'")
                raise Exception("Undefined variable")
            else:
                # Check of het een const is
                var_type = st.symbols[var_name]
                if "const" in var_type:
                    # Als je hier onderscheid wilt maken tussen lezen en schrijven,
                    # kun je die check verder toespitsen.
                    print(f"[ Error ] line {line}, position {pos}: "
                          f"assignment to constant variable '{var_name}' is not allowed")
                    raise Exception("Assignment to constant variable")

    def get_symbol_type_for_id(self, var_name):
        """
        Haal het type uit de symbooltabel (en strip 'const ' prefix als die er is).
        """
        if self.current_function in self.symbol_tables:
            st = self.symbol_tables[self.current_function]
            if var_name in st.symbols:
                t = st.symbols[var_name]
                if t.startswith("const "):
                    t = t.replace("const ", "")
                return t
        return None

    def split_base_and_pointerlevel(self, type_str):
        """
        Haal het basistype en pointerniveau uit een type als 'int***' -> ('int', 3).
        Negeert 'const ' prefix.
        """
        if not type_str:
            return None, 0

        type_str = type_str.strip()
        type_str = type_str.replace("const ", "")  # even negeren voor pointer-check
        pointer_level = 0
        base = []
        for c in type_str:
            if c == '*':
                pointer_level += 1
            else:
                base.append(c)
        base_type = "".join(base).strip()
        return base_type, pointer_level

    def infer_type(self, node):
        """
        Bepaalt of node 'char', 'int', 'float' of bijvoorbeeld 'int*', 'int**' is.
        Geeft None als het niet te achterhalen is.
        """
        if isinstance(node, LiteralNode):
            if type(node.value) is str:
                text = node.value
                # Check op char-literal ('a')
                if len(text) >= 2 and text.startswith("'") and text.endswith("'"):
                    return 'char'
                # Check op float
                if '.' in text:
                    return 'float'
                # Anders gaan we uit van int
                return 'int'
            else:
                if type(node.value) is int:
                    return 'int'
                if type(node.value) is float:
                    return 'float'

        if isinstance(node, IdentifierNode):
            return self.get_symbol_type_for_id(node.value)

        if isinstance(node, CastNode):
            cast_type = node.type.value
            if cast_type.startswith("const "):
                cast_type = cast_type.replace("const ", "")
            return cast_type

        if isinstance(node, (AddSubNode, MulDivNode, PowerNode,
                             RelationalNode, AndOrNode, ShiftNode,
                             BitwiseNode)):
            left_type = self.infer_type(node.leftChild)
            right_type = self.infer_type(node.rightChild)
            return self.richer_type(left_type, right_type)

        if isinstance(node, UnaryNode):
            op = node.operator
            child_type = self.infer_type(node.operand)
            if op == '!':
                # logische operator -> resulteert in int
                return 'int'
            return child_type

        if isinstance(node, ParensNode):
            # Let op: in jouw code lijkt de ParensNode meerdere children te
            # bevatten, maar meestal heeft '(expr)' er maar één.
            # Pas dit indien nodig aan.
            if len(node.child_nodes) == 1:
                return self.infer_type(node.child_nodes[0])
            elif len(node.child_nodes) >= 2:
                left_type = self.infer_type(node.child_nodes[0])
                right_type = self.infer_type(node.child_nodes[1])
                return self.richer_type(left_type, right_type)
            return None

        if isinstance(node, AddressOfNode):
            # Bepaal het type van de variabele waar we het adres van nemen
            var_type = self.infer_type(node.child_nodes[0])
            if var_type is None:
                return None
            base, pl = self.split_base_and_pointerlevel(var_type)
            # &var -> pointer level met 1 verhogen
            return base + '*' * (pl + 1)

        if isinstance(node, DereferenceOfNode):
            # Bepaal het type van de pointer die we dereferencen
            var_type = self.infer_type(node.child_nodes[0])
            if var_type is None:
                return None
            base, pl = self.split_base_and_pointerlevel(var_type)
            if pl > 0:
                # * (pointer - 1)
                return base + '*' * (pl - 1)
            else:
                # Als het geen pointer was, kan het in principe niet
                return None

        return None

    def richer_type(self, t1, t2):
        """
        Geeft het 'rijkere' type terug (bv. 'float' wint van 'int').
        Bij pointers is dit lastiger, dus als een van beide pointers is en de andere niet,
        laten we de return op None (of we doen geen promotie).
        """
        if not t1:
            return t2
        if not t2:
            return t1

        # Als één of beide pointertypes zijn, geen scalaire promotie
        if '*' in t1 or '*' in t2:
            # Pointers niet mengen met int/float
            # Doe evt. strengere checks, maar hier laten we het
            if t1 == t2:
                return t1
            return None

        # Anders gaat het om char/int/float:
        if self.type_ranks[t1] >= self.type_ranks[t2]:
            return t1
        else:
            return t2

    def unify_types(self, left_node, right_node):
        """
        Probeert left_node en right_node op hetzelfde type te brengen (char->int->float promotie).
        Voor pointertypes doet deze code geen echte conversie, enkel check op mismatch.
        """
        left_type = self.infer_type(left_node)
        right_type = self.infer_type(right_node)

        if not left_type or not right_type:
            return left_node, right_node

        # Promoot 'char' direct naar 'int' (C-like integer promotion)
        if left_type == 'char':
            left_node = CastNode(TypeNode('int'), left_node)
            left_type = 'int'
        if right_type == 'char':
            right_node = CastNode(TypeNode('int'), right_node)
            right_type = 'int'

        # Als beide niet-pointer zijn, kun je ranks vergelijken
        if not ('*' in left_type or '*' in right_type):
            left_rank = self.type_ranks[left_type]
            right_rank = self.type_ranks[right_type]

            if left_rank < right_rank:
                left_node = CastNode(TypeNode(right_type), left_node)
            elif left_rank > right_rank:
                right_node = CastNode(TypeNode(left_type), right_node)

        return left_node, right_node

    def parse_literal(self, text):
        """
        Helper voor folding.
        """
        if isinstance(text, str):
            text = text.strip()
            if len(text) >= 2 and text.startswith("'") and text.endswith("'"):
                c = text[1:-1]
                return ord(c)
        elif isinstance(text, float):
            try:
                return float(text)
            except ValueError:
                pass
        try:
            return int(text)
        except ValueError:
            return 0

    def change_type(self, node, new_type):
        """
        Verander type van een LiteralNode of CastNode (gebruikt in folding).
        """
        if isinstance(node, LiteralNode):
            new_value = self.parse_literal(node.value)
            if new_type == 'char':
                new_value = chr(new_value)
            if new_type == 'int':
                new_value = int(new_value)
            if new_type == 'float':
                new_value = float(new_value)
            node.value = new_value
        elif isinstance(node, CastNode):
            node.type.value = new_type
        return node

    def cast_to_literal(self, node):
        """
        Converteer CastNode -> LiteralNode als de cast child een LiteralNode is.
        """
        while isinstance(node, CastNode) and isinstance(node.child_nodes[1], CastNode):
            node = node.child_nodes[1]

        if isinstance(node, CastNode) and isinstance(node.child_nodes[1], LiteralNode):
            literal_node = node.child_nodes[1]
            cast = node.child_nodes[0].value
            return self.change_type(literal_node, cast)

        return node

    def const_to_literal(self, node):
        """
        maakt van const node een literal zodat folding hierop werkt
        """
        while isinstance(node, ConstNode) and isinstance(node.child_nodes[1], ConstNode):
            node = node.child_nodes[1]

        if isinstance(node, ConstNode) and isinstance(node.child_nodes[1], ConstNode):
            literal_node = node.child_nodes[1]
            cast = node.child_nodes[0].value
            return self.change_type(literal_node, cast)

        return node

    def process_cast_and_fold(self, *nodes):
        """
        helper functie om casting en folding te doen (zodat je niet elke keer 4 lines moet typen)
        """
        processed_nodes = []
        for node in nodes:
            if node:
                node = self.replace_with_constant(node)
                node = self.cast_to_literal(node)
                node = self.const_to_literal(node)
                processed_nodes.append(node)
        return tuple(processed_nodes)

    def check_pointer_compatibility(self, declared_type, expr_type, line, pos):
        """
        Controleer of pointerniveau (en basistype) van beide types overeenkomen
        als het pointers zijn. Anders raise je een error.
        Voorbeeld:
          declared_type: "int**"
          expr_type:     "int***"
        mismatch -> error
        """

        if not declared_type or not expr_type:
            return  # We kunnen niet verder checken

        # Haal base & pointer level
        base_decl, pl_decl = self.split_base_and_pointerlevel(declared_type)
        base_expr, pl_expr = self.split_base_and_pointerlevel(expr_type)

        # Als één van beide geen pointer is, maar er is wel een '*'
        if pl_decl == 0 and pl_expr == 0:
            # Beide geen pointer -> hier niets doen
            return

        # Als het basistype verschilt (int vs float vs char enz.)
        # maar let op: in C kun je int* en float* niet zomaar casten
        # zonder expliciete melding. Hier dus strict handhaven.
        if base_decl != base_expr:
            print(f"[ Error ] line {line}, position {pos}: "
                  f"pointer base mismatch: '{declared_type}' vs '{expr_type}'")
            raise Exception("Pointer base mismatch")

        # Check pointer-level
        if pl_decl != pl_expr:
            print(f"[ Error ] line {line}, position {pos}: "
                  f"pointer level mismatch: '{declared_type}' vs '{expr_type}'")
            raise Exception("Pointer level mismatch")

    def replace_with_constant(self, node):

        if isinstance(node, IdentifierNode):

            # print(f"Checking if {node.value} is a constant")

            symbol_table = self.symbol_tables[self.current_function]

            constant_value = symbol_table.get_constant(node.value)

            # print(constant_value)

            if constant_value is not None:
                return LiteralNode(constant_value)

        return node
