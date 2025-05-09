from antlr4.tree.Tree import TerminalNode

from src.antlr_files.GrammarLexer import GrammarLexer
from src.antlr_files.GrammarParser import GrammarParser
from src.antlr_files.GrammarVisitor import GrammarVisitor
from antlr4 import FileStream, CommonTokenStream
from src.parser.TransformHelperFunctions import *
from src.parser.TreeNode import *
from src.parser.AST import AST
import copy
import os


class SymbolTable:
    def __init__(self, function_name):
        self.function_name = function_name
        self.symbols = {}
        self.constants = {}
        self.children = []
        self.parent: SymbolTable = None
        self.functions = {}

    def define_symbol(self, var_name, var_type, line, pos):
        if self.is_defined(var_name):
            print(f"[ Error ] line {line}, position {pos}: "
                  f"redefinition of existing variable '{var_name}' in function '{self.function_name}'")
            raise Exception("Redeclaration error")
        self.symbols[var_name] = var_type

    def is_defined(self, var_name):
        return var_name in self.symbols

    def __repr__(self):
        return f"SymbolTable({self.function_name}): {self.symbols}"

    def define_constant(self, name, value):
        if not name in self.constants:
            self.constants[name] = value

    def get_constant(self, name):
        if name in self.constants:
            return self.constants[name]
        else:
            # print(f"[Warning] Constant '{name}' not found in the symbol table.")
            return None

    def lookup_symbol(self, name):
        if name in self.symbols:
            return self.symbols[name], self

        # Kijk in parent-table als die bestaat
        if self.parent is not None:
            return self.parent.lookup_symbol(name)

        return None, None


class CSTtoASTTransformer(GrammarVisitor):
    def __init__(self):

        self.ast = None
        self.folding = None

        # Eén symbol table per functie
        self.symbol_tables = {}
        self.current_function = None

        self.global_var_nodes = []

        # Include headers tracking
        self.includes = set()
        self.include_nodes = set()

        # Track defined include guards
        self.include_guards = set()
        self.include_guard_nodes = set()

        self.processed_files_via_guards = set()
        self.currently_parsing_guards = []
        self.include_paths = ['.']
        self.current_file_path_stack = []

        self.enum_values = {}
        self.enum_nodes = []

        self.defines = {}
        self.define_nodes = set()

        self.comment_nodes = []

        self.function_nodes = []
        self.functions = {}  # {name: {"signature": sig, "declared": False, "defined": False, "line": line}}

        self.structs = {}
        self.struct_nodes = []

        self.unions = {}
        self.union_nodes = []

        self.typedefs = {}
        self.typedef_nodes = []

        self.pointer_to_array = {}

        # Let op: ranks voor char/int/float. Pointers must be handled separately.
        self.type_ranks = {
            'char': 0,
            'int': 1,
            'float': 2
        }

        self.current_expr_node = None  # help for pointer checks

    # ---------------------------------------------------------------------
    # 3.  transform  ->   bouw de uiteindelijke Program-root
    # ---------------------------------------------------------------------
    def transform(self, tree, folding=False):
        self.folding = folding
        self.visit(tree)  # vult alle verzamel-lijsten

        program = ProgramNode(value="Program")

        for node in (*self.include_nodes,
                     *self.comment_nodes,
                     *self.typedef_nodes,
                     *self.define_nodes,
                     *self.enum_nodes,
                     *self.struct_nodes,
                     *self.union_nodes,
                     * self.global_var_nodes,
                     *self.function_nodes
                     ):
            program.append_child(node)

        self.ast = AST(program)

        # print de symbol tables
        for name, table in self.symbol_tables.items():
            print(f"Symbol table for {name}: {table}")

        return self.ast

    # ------------------------------------------------
    # Grammar start
    # ------------------------------------------------
    def visitStart(self, ctx: GrammarParser.StartContext):

        # ---------- 0. globale symbol-table -------------------------------
        if "global" not in self.symbol_tables:
            self.symbol_tables["global"] = SymbolTable("global")
        self.current_function = "global"

        # ---------- 1. include-guards / includes / defines ----------------
        for ig in ctx.includeGuardStart():     self.visitIncludeGuardStart(ig)
        for ig in ctx.includeGuardEnd():       self.visitIncludeGuardEnd(ig)
        for inc in ctx.includes():        self.visitIncludes(inc)
        for sc in ctx.standaloneComment():
            cn = self.visit(sc)  # maakt een CommentNode
            self.comment_nodes.append(cn)
        # for d in ctx.define():            self.define_nodes.add(self.visitDefine(d))

        # ---------- 2. alle globalDeclarations (voor én na main) ----------
        for gd in ctx.globalDeclarations():
            first = gd.getChild(0)

            # ── 0.  plain variable definitions / declarations ──────────────



            # functies
            if isinstance(first, GrammarParser.FunctionDefinitionContext):
                # main() zit nooit in globalDeclarations
                self.function_nodes.append(self.visitFunctionDefinition(first))

            elif isinstance(first, GrammarParser.DefinitionContext):
                def_node = self.visitDefinition(first)  # builds symbol table entry
                self.global_var_nodes.append(def_node)  # keep for the AST
                continue

            elif isinstance(first, GrammarParser.DeclarationContext):
                decl_node = self.visitDeclaration(first)
                self.global_var_nodes.append(decl_node)
                continue

            elif isinstance(first, GrammarParser.FunctionDeclarationContext):
                self.function_nodes.append(self.visitFunctionDeclaration(first))

            # enum op top-niveau
            elif isinstance(first, GrammarParser.EnumDeclarationContext):
                self.enum_nodes.append(self.visitEnumDeclaration(first))

            # struct declaration
            elif isinstance(first, GrammarParser.FunctionDeclarationContext):
                self.function_nodes.append(self.visitFunctionDeclaration(first))

            elif isinstance(first, GrammarParser.StructDeclarationContext):
                struct_node = self.visitStructDeclaration(first)
                self.structs[struct_node.name] = struct_node
            elif isinstance(first, GrammarParser.UnionDeclarationContext):
                union_node = self.visitUnionDeclaration(first)
                self.unions[union_node.name] = union_node

            elif isinstance(first, GrammarParser.DefineContext):
                macro_node = self.visitDefine(first)
                self.define_nodes.add(macro_node)

            elif isinstance(first, GrammarParser.IncludeGuardStartContext):
                guard_name = first.ID(0).getText()
                is_skipping_this_guard = guard_name in self.include_guards # Is de guard al eerder gedefinieerd?

                if not is_skipping_this_guard:
                    self.include_guards.add(guard_name)
                    for child_of_guard_content in first.children[4:-1]:
                        if hasattr(child_of_guard_content, 'accept'):
                            child_of_guard_content.accept(self)
                else:
                    print(f"[Info] Skipping content of already processed guard: {guard_name}")
                self.define_nodes.add(self.visitIncludeGuardStart(first))

            elif isinstance(first, GrammarParser.IncludeGuardEndContext):
                guard_name = first.ID(0).getText()
                if guard_name in self.include_guards:
                    self.include_guards.remove(guard_name)
                else:
                    print(f"[Warning] Unmatched include guard end: {guard_name}")
                self.define_nodes.add(self.visitIncludeGuardEnd(first))

            elif isinstance(first, GrammarParser.TypedefDeclarationContext):
                typedef_node = self.visitTypedefDeclaration(first)
                # Hier kan je de typedef_node toevoegen aan een lijst of dictionary als dat nodig is
                self.typedef_nodes.append(typedef_node)
                self.typedefs[typedef_node.identifier_node.value] = typedef_node

            elif isinstance(first, GrammarParser.StandaloneCommentContext):
                comment_node = self.visit(first)  # Zal visitStandaloneComment aanroepen
                self.comment_nodes.append(comment_node)  # Tijdelijk misbruik van function_nodes


        for name, info in self.functions.items():
            if info["declared"] and not info["defined"]:
                l = info["declarations"][0]["line"]
                raise Exception(f"[Warning] line {l}: "
                                f"no definition found for function '{name}' in current file")

        # ---------- 3. main() – staat altijd afzonderlijk -----------------
        main_ctx = ctx.mainFunction()  # precies één volgens de grammar
        if main_ctx is None:
            raise Exception("[Error] geen main-functie gevonden")

        self.visitMainFunction(main_ctx)

        for name, info in self.functions.items():
            if info["declared"] and not info["defined"]:
                l = info["line"]
                raise Exception(f"[Error] line {l}: "
                                f"no definition found for function '{name}'")
        # ---------- 4. klaar ---------------------------------------------

        return []  # alle knopen zitten nu in de lijsten

    # ---------------------------------------------------------------------
    # 1.  visitMainFunction  ->   zet main() als volwaardige FunctionDefinitionNode
    # ---------------------------------------------------------------------
    def visitMainFunction(self, ctx: GrammarParser.MainFunctionContext):
        # --------------------------------------------------
        # 0.  symbol-table voor main() aanmaken  <--- NIEUW
        # --------------------------------------------------
        if "main" not in self.symbol_tables:
            self.symbol_tables["main"] = SymbolTable("main")
            # parent = global, zodat upslope-lookups blijven werken
            self.symbol_tables["main"].parent = self.symbol_tables["global"]

        old_function = self.current_function  # bewaar vorige scope
        self.current_function = "main"  # <--- BELANGRIJK

        # --------------------------------------------------
        # 1.  body opbouwen
        # --------------------------------------------------
        body = BlockNode(isDifferentScope=True)
        for stmt_ctx in ctx.statement():
            stmt_node = self.visit(stmt_ctx)
            stmt_node.source_text = stmt_ctx.getText()
            body.add_statement(stmt_node)

        if ctx.ret():
            body.add_statement(self.visit(ctx.ret(0)))

        # --------------------------------------------------
        # 2.  main in globale symbol-table registreren
        # --------------------------------------------------
        global_table = self.symbol_tables["global"]
        if not global_table.is_defined("main"):
            global_table.define_symbol("main", "int",
                                       ctx.start.line, ctx.start.column)

        # (optioneel) ook in self.functions zodat _check_function_call werkt
        sig = ("int", tuple())
        self.functions.setdefault("main",
                                  {"signature": sig, "declared": True,
                                   "defined": True, "line": ctx.start.line})

        # --------------------------------------------------
        # 3.  FunctionDefinitionNode bouwen
        # --------------------------------------------------
        main_node = FunctionDefinitionNode(
            TypeNode("int"),
            IdentifierNode("main"),
            [],
            body,
        )
        self.function_nodes.append(main_node)

        self.current_function = old_function
        return None

    def visitRet(self, ctx: GrammarParser.RetContext):
        return ReturnNode(self.visit(ctx.expr()))

    def visitReturnType(self, ctx: GrammarParser.ReturnTypeContext):
        if ctx.getChild(0).getText() == 'void':
            return TypeNode('void')
        else:
            return self.visit(ctx.getChild(0))

    # -------------------------------------------------
    # Includes
    # -------------------------------------------------

    def visitIncludeGuardStart(self, ctx:GrammarParser.IncludeGuardStartContext):
        guard = ctx.guardName.text
        if guard in self.include_guards:
            self.currently_parsing_guards.append(guard)
            return None

        self.include_guards.add(guard)
        self.currently_parsing_guards.append(guard)
        return IncludeGuardNode(guard, is_active_and_skipping=False)

    def visitIncludeGuardEnd(self, ctx:GrammarParser.IncludeGuardEndContext):
        if not self.currently_parsing_guards:
            print(f"[Warning] stray #endif at line {ctx.start.line}")
            return None
        guard = self.currently_parsing_guards.pop()
        self.processed_files_via_guards.add(guard)
        return IncludeGuardNode(guard)

    def visitIncludes(self, ctx: GrammarParser.IncludesContext):
        if not ctx:
            return None

        header_name_text = ""
        is_system_include = False
        is_quoted_include = False  # For the IncludeNode AST

        if ctx.STRING_LITERAL():  # Form: #include "file.h"
            header_name_text = ctx.STRING_LITERAL().getText()[1:-1]  # Verwijder quotes
            is_system_include = False
            is_quoted_include = True
        elif ctx.getChild(1):  # Form: #include <file.h> (aanname: path() is de regel voor de bestandsnaam)
            # De extractie van header_name_text hangt sterk af van uw 'path' grammaticaregel.
            header_name_text = ctx.getChild(1).getText()
            is_system_include = True
            is_quoted_include = False
        else:
            # Onbekende include-structuur volgens de grammatica
            print(f"[Warning] line {ctx.start.line}: Could not parse include directive: {ctx.getText()}")
            return None

        if not header_name_text:
            return None

        if header_name_text not in self.includes:
            self.includes.add(header_name_text)


            include_ast_node = IncludeNode(header_name_text, is_quoted_include)
            self.include_nodes.add(include_ast_node)

            absolute_file_path = self._find_file(header_name_text, is_system_include)

            if absolute_file_path:
                print(f"[Info] Processing include: '{header_name_text}' (Path: {absolute_file_path})")

                prev_len_enum_nodes = len(self.enum_nodes)
                prev_len_struct_nodes = len(self.struct_nodes)
                prev_len_function_nodes = len(self.function_nodes)
                prev_define_nodes_snapshot = self.define_nodes.copy()


                self._parse_included_file_content(absolute_file_path)

                newly_added_defines_or_guards = self.define_nodes - prev_define_nodes_snapshot
                for node in list(newly_added_defines_or_guards):
                    if isinstance(node,
                                  (DefineNode, IncludeGuardNode)):
                        include_ast_node.append_child(node)
                        self.define_nodes.remove(node)

                # EnumNodes
                new_enums_for_parenting = []
                remaining_enums_in_global_list = []
                for i in range(prev_len_enum_nodes, len(self.enum_nodes)):
                    node = self.enum_nodes[i]
                    if isinstance(node, EnumNode):
                        new_enums_for_parenting.append(node)
                    else:
                        remaining_enums_in_global_list.append(node)
                for node in new_enums_for_parenting:
                    include_ast_node.append_child(node)
                self.enum_nodes = self.enum_nodes[:prev_len_enum_nodes] + remaining_enums_in_global_list

                # StructNodes
                new_structs_for_parenting = []
                remaining_structs_in_global_list = []
                for i in range(prev_len_struct_nodes, len(self.struct_nodes)):
                    node = self.struct_nodes[i]
                    if isinstance(node, StructNode):
                        new_structs_for_parenting.append(node)
                    else:
                        remaining_structs_in_global_list.append(node)
                for node in new_structs_for_parenting:
                    include_ast_node.append_child(node)
                self.struct_nodes = self.struct_nodes[:prev_len_struct_nodes] + remaining_structs_in_global_list

                # FunctionNodes (FunctionDefinitionNode, FunctionDeclarationNode)
                new_functions_for_parenting = []
                remaining_functions_in_global_list = []
                for i in range(prev_len_function_nodes, len(self.function_nodes)):
                    node = self.function_nodes[i]
                    if isinstance(node, (FunctionDefinitionNode, FunctionDeclarationNode)):
                        new_functions_for_parenting.append(node)
                    else:
                        remaining_functions_in_global_list.append(node)
                for node in new_functions_for_parenting:
                    include_ast_node.append_child(node)
                self.function_nodes = self.function_nodes[:prev_len_function_nodes] + remaining_functions_in_global_list

            else:
                line, pos = ctx.start.line, ctx.start.column
                if not is_system_include:
                    print(f"[Warning] line {line}, position {pos}: Header file '{header_name_text}' not found.")
        return None

    # -------------------------------------------------
    # Function Call
    # -------------------------------------------------

    def check_stdio_included(self):
        if "<stdio.h>" not in self.includes:
            raise Exception("Error: #include <stdio.h> is required for printf/scanf.")

    def visitPrintfCall(self, ctx: GrammarParser.PrintfCallContext):
        self.check_stdio_included()  # Bestaande stdio.h check

        arg_nodes = self.visitArgumentList(ctx.argumentList())

        if not arg_nodes:
            line = ctx.start.line
            pos = ctx.start.column
            raise Exception(
                f"[Error] line {line}, position {pos}: printf requires at least one argument (the format string).")

        format_string_node = arg_nodes[0]
        printf_call_line = ctx.start.line
        printf_call_pos = ctx.start.column

        is_valid_format_arg = False
        if isinstance(format_string_node, LiteralNode):
            if isinstance(format_string_node.value, str):
                is_valid_format_arg = True

        if not is_valid_format_arg:
            arg_text = ""
            if hasattr(format_string_node, 'value'):
                arg_text = str(format_string_node.value)
            elif hasattr(format_string_node, 'name'):  # bv. IdentifierNode
                arg_text = str(format_string_node.name)
            else:
                arg_text = type(format_string_node).__name__

            raise Exception(
                f"[Error] line {printf_call_line}, position {printf_call_pos}: "
                f"the first argument to printf (the format string) must be a string literal. "
                f"Found: '{arg_text}'."
            )

        processed_format = process_string_literal(format_string_node.value)
        format_string_node.value = processed_format  # Update de node waarde met de verwerkte string

        format_specifiers = []

        temp_processed_format_iter = iter(enumerate(processed_format))
        for i, char in temp_processed_format_iter:
            if char == '%':
                if i + 1 < len(processed_format):
                    next_char = processed_format[i + 1]
                    if next_char in 'diouxXfFeEgGaAcspn%':
                        format_specifiers.append(next_char)

        final_args = []
        for n_idx, n_arg_node in enumerate(arg_nodes[1:]):
            if isinstance(n_arg_node, IdentifierNode):
                var_name = n_arg_node.value

                st = self.symbol_tables[self.current_function]
                constant_value = None
                temp_st = st
                while temp_st is not None:
                    if var_name in temp_st.constants:
                        constant_value = temp_st.constants[var_name]
                        break
                    temp_st = temp_st.parent

                if constant_value is not None:
                    final_args.append(LiteralNode(constant_value))
                else:
                    final_args.append(n_arg_node)
            else:
                format_specifier = format_specifiers[n_idx] if n_idx < len(format_specifiers) else None

                if format_specifier and format_specifier == 's':
                    if isinstance(n_arg_node, LiteralNode) and not isinstance(n_arg_node.value, str):
                        n_arg_node.value = str(n_arg_node.value)

                final_args.append(n_arg_node)

        return PrintfNode(format_string_node, final_args)

    def visitScanfCall(self, ctx: GrammarParser.ScanfCallContext):
        self.check_stdio_included()
        arg_nodes = self.visitArgumentList(ctx.argumentList())

        format_string = arg_nodes[0]

        final_args = []
        for n in arg_nodes[1:]:
            if isinstance(n, IdentifierNode):
                var_name = n.value
                if var_name in self.symbol_tables[self.current_function].constants:
                    cval = self.symbol_tables[self.current_function].constants[var_name]
                    final_args.append(LiteralNode(cval))
                else:
                    final_args.append(n)
            else:
                final_args.append(n)

        return ScanfNode(format_string, final_args)

    # -------------------------------------------------
    # Loops
    # -------------------------------------------------
    def visitWhileLoop(self, ctx: GrammarParser.WhileLoopContext):
        condition = self.visit(ctx.expr())
        # Visit the block
        block_node = self.visit(ctx.block())

        return WhileNode(condition, block_node)

    def visitForLoop(self, ctx: GrammarParser.ForLoopContext):
        # Translate to While loop
        parent_function_name = self.current_function
        parent_table = self.symbol_tables[parent_function_name]

        loop_scope_name = f"{parent_function_name}_for_{ctx.start.line}"
        loop_symbol_table = SymbolTable(loop_scope_name)
        loop_symbol_table.parent = parent_table

        self.symbol_tables[loop_scope_name] = loop_symbol_table
        old_function = self.current_function
        self.current_function = loop_scope_name

        init = self.visit(ctx.forInit()) if ctx.forInit() else None
        condition = self.visit(ctx.condition()) if ctx.condition() else None
        update = self.visit(ctx.update()) if ctx.update() else None
        new_while_block = self.visit(ctx.block())

        # Create a list of statements, starting with the initialization (if it exists)
        statements = []
        if init:
            statements.append(init)

        # Create the WhileNode. If there's no condition, use a LiteralNode with the value 1 (true)
        if condition:
            while_node = WhileNode(condition, new_while_block)
        else:
            while_node = WhileNode(LiteralNode(1), new_while_block)  # Always true

        statements.append(while_node)

        # Add the update at the end of the block

        while_node.isForLoop = True
        while_node.increment = update

        # Create a BlockNode to encapsulate the statements
        block_node = BlockNode("For loop to while loop translation")
        for stmt in statements:
            block_node.add_statement(stmt)

        self.current_function = old_function

        return block_node

    def visitDoWhileLoop(self, ctx: GrammarParser.DoWhileLoopContext):
        block_node = self.visit(ctx.block())
        condition = self.visit(ctx.expr())
        return DoWhileNode(condition, block_node)

    # -------------------------------------------------
    # define
    # -------------------------------------------------
    def visitDefine(self, ctx: GrammarParser.DefineContext):
        macro_name = ctx.ID().getText()
        macro_name_ast_node = MacroNode(macro_name)

        value_node = None

        if ctx.const():
            value_node = self.visit(ctx.const())
        elif ctx.expr():
            value_node = self.visit(ctx.expr())
        elif ctx.type_():
            value_node = self.visit(ctx.type_())

        if value_node is not None:
            self.defines[macro_name] = value_node

        return DefineNode(macro_name_ast_node, value_node)

    # ------------------------------------------------
    # Block
    # ------------------------------------------------
    def visitBlock(self, ctx: GrammarParser.BlockContext):
        block_node = BlockNode(True)

        # Make different symbol table for the block
        block_scope_name = f"anonymous_block_{ctx.start.line}"
        block_symbol_table = SymbolTable(block_scope_name)
        block_symbol_table.parent = self.symbol_tables[self.current_function]
        self.symbol_tables[block_scope_name] = block_symbol_table
        self.current_function = block_scope_name

        for i in range(1, ctx.getChildCount() - 1):
            child_ctx = ctx.getChild(i)
            ast_node_for_child = self.visit(child_ctx)  # visit kan StatementNode of CommentNode teruggeven

            if ast_node_for_child:
                # Ervan uitgaande dat BlockNode.add_statement CommentNodes accepteert
                # (bijv. als CommentNode een subklasse is van een algemene StatementCompatibleNode)
                # of als BlockNode een aparte methode heeft zoals append_child_or_comment.
                block_node.add_statement(ast_node_for_child)  # Of block_node.append_child(...)

        self.current_function = self.symbol_tables[self.current_function].parent.function_name

        self.symbol_tables[self.current_function].children.append(block_symbol_table)

        return block_node

    # ------------------------------------------------
    # Comments
    # ------------------------------------------------

    def visitStandaloneComment(self, ctx: GrammarParser.StandaloneCommentContext):
        return CommentNode(ctx.getText(), is_standalone=True)

    def visitInlineComment(self, ctx: GrammarParser.StandaloneCommentContext):
        return CommentNode(ctx.getText(), is_standalone=False)

    def visitStatement(self, ctx: GrammarParser.StatementContext):
        statement_node = self.visit(ctx.getChild(0))
        # If there's an inline comment, attach it
        for i in range(1, ctx.getChildCount()):
            if isinstance(ctx.getChild(i), GrammarParser.StandaloneCommentContext):
                statement_node.append_child(self.visit(ctx.getChild(i)))
        return statement_node

    # ------------------------------------------------
    # Initializer (array initializer block)
    # ------------------------------------------------

    def visitInitializer(self, ctx: GrammarParser.InitializerContext):
        arr_node = ArrayNode()  # We'll store sub-initializers or expressions as children.

        if ctx.initList() is not None:
            for elem in ctx.initList().initElement():
                if elem.initializer():
                    # Nested initializer: e.g. {1,2,3} inside bigger braces
                    nested = self.visitInitializer(elem.initializer())
                    arr_node.append_child(nested)
                else:
                    # It's an expression
                    expr_node = self.visit(elem.expr())
                    arr_node.append_child(expr_node)

        # Set the value to the current size of the array (number of child nodes)
        arr_node.value = arr_node.value + '[' + str(len(arr_node.child_nodes)) + ']'
        return arr_node

    # ------------------------------------------------
    # Literals
    # ------------------------------------------------

    def visitLiteralSupport(self, ctx: GrammarParser.LiteralSupportContext):
        node_text = ctx.getText()

        # Strings met dubbele quotes: "Hello world"
        if len(node_text) >= 2 and node_text.startswith('"') and node_text.endswith('"'):
            # Verwijder de omringende dubbele quotes
            unquoted = node_text[1:-1]
            node = LiteralNode(unquoted)

        # Karakter-literals met enkele quotes: 'x'
        elif len(node_text) >= 2 and node_text.startswith("'") and node_text.endswith("'"):
            # Verwijder de omringende enkele quotes
            content = node_text[1:-1]
            # Decode C-escape-sequenties zoals '\\n' -> '\n'
            decoded_char = decode_char_literal(content)
            node = LiteralNode(decoded_char)

        else:
            # Anders (e.g. numerieke literal, etc.)
            node = LiteralNode(node_text)

        # Inferred type
        t = self.infer_type(node)

        # Indien het literal een getal is of iets anders, probeer te converteren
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
            # Bijv. t == 'int' of 'float' of 'char'
            if t == 'int':
                try:
                    node.value = int(node.value)
                except ValueError:
                    pass
            elif t == 'float':
                try:
                    node.value = float(node.value)
                except ValueError:
                    pass
            # Bij t == 'char' laten we het gewoon zo; 'x' is dan 1 karakter

        # Als het een ConstNode is, registreren in symbol table (optioneel)
        if isinstance(node, ConstNode):
            self.symbol_tables[self.current_function].define_constant(node_text, node.value)

        return node

    def visitLiteral(self, ctx: GrammarParser.LiteralContext):
        node_text = ctx.getText()

        # Strings met dubbele quotes: "Hello world"
        if len(node_text) >= 2 and node_text.startswith('"') and node_text.endswith('"'):
            # Verwijder de omringende dubbele quotes
            unquoted = node_text[1:-1]
            node = LiteralNode(unquoted)

        # Karakter-literals met enkele quotes: 'x'
        elif len(node_text) >= 2 and node_text.startswith("'") and node_text.endswith("'"):
            # Verwijder de omringende enkele quotes
            content = node_text[1:-1]
            # Decode C-escape-sequenties zoals '\\n' -> '\n'
            decoded_char = decode_char_literal(content)
            node = LiteralNode(decoded_char)

        else:
            # Anders (e.g. numerieke literal, etc.)
            node = LiteralNode(node_text)

        # Inferred type
        t = self.infer_type(node)

        # Indien het literal een getal is of iets anders, probeer te converteren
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
            # Bijv. t == 'int' of 'float' of 'char'
            if t == 'int':
                try:
                    node.value = int(node.value)
                except ValueError:
                    pass
            elif t == 'float':
                try:
                    node.value = float(node.value)
                except ValueError:
                    pass
            # Bij t == 'char' laten we het gewoon zo; 'x' is dan 1 karakter

        # Als het een ConstNode is, registreren in symbol table (optioneel)
        if isinstance(node, ConstNode):
            self.symbol_tables[self.current_function].define_constant(node_text, node.value)

        return node

    def visitIdentifier(self, ctx: GrammarParser.IdentifierContext):
        line = ctx.start.line
        pos = ctx.start.column
        var_name = ctx.getText()

        node = IdentifierNode(var_name)

        # Chech if it's a macro, if so replace it with the value
        if var_name in self.defines:
            print(f"[ Info ] line {line}, position {pos}: macro '{var_name}' replaced with its value")
            return copy.deepcopy(self.defines[var_name])
        if var_name in self.enum_values:
            return LiteralNode(self.enum_values[var_name])
        return node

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

    # ------------------------------------------------
    # Address & Dereference
    # ------------------------------------------------

    def visitAddressOf(self, ctx: GrammarParser.AddressOfContext):
        """
        Herkent &a of &a[0], &a[i], etc.
        Bouwt een AddressOfNode met eventueel een onderliggend ArrayAccessNode.
        """
        line = ctx.start.line
        pos = ctx.start.column

        var_name = ctx.ID().getText()
        st = self.symbol_tables[self.current_function]
        if not st.is_defined(var_name):
            print(f'[ Error ] line {line}, position {pos}: use of undefined variable \"{var_name}\"')
            raise Exception('Undefined variable')

        var_type = st.symbols[var_name]
        base_type, declared_dims = parse_array_type(var_type)

        # Verwerk alle optionele bracketexpressies: [ expr ] [ expr ] ...
        array_indices = []
        # We weten niet precies welke child-indices de '[' zijn, dus we doorlopen getChildren()
        # (of we tellen in een lus). Hier is één manier:
        child_count = ctx.getChildCount()
        i = 2  # 0 = '&', 1 = ID, dus start bij 2
        while i < child_count:
            if ctx.getChild(i).getText() == '[':
                index_expr_ctx = ctx.getChild(i + 1)
                idx_node = self.visit(index_expr_ctx)
                array_indices.append(idx_node)
                i += 3  # sla '[' expr ']' over
            else:
                i += 1

        # Check of we indices hebben
        if len(array_indices) == 0:
            # Gewoon &a
            return AddressOfNode(IdentifierNode(var_name))
        else:
            # &a[...]
            if len(array_indices) > len(declared_dims):
                print(f'[ Error ] line {line}, position {pos}: too many indexes for array \"{var_name}\".')
                raise Exception('Array dimension mismatch')

            # Eventueel vereisen dat je exact evenveel indexen als dims hebt
            if len(array_indices) < len(declared_dims):
                print(f'[ Error ] line {line}, position {pos}: not enough indexes for array \"{var_name}\".')
                raise Exception('Partial indexing not allowed')

            # Bouw een ArrayAccessNode voor a[i][j]...
            arr_node = ArrayAccessNode(IdentifierNode(var_name), array_indices)
            return AddressOfNode(arr_node)

    def visitTerminal(self, node):
        # maak er een identifier node van
        node = IdentifierNode(node.getText())
        return node

    def visitDereferenceOf(self, ctx: GrammarParser.DereferenceOfContext):
        amount_of_dereferences = 0
        while ctx.getChild(amount_of_dereferences).getText() == '*':
            amount_of_dereferences += 1

        # De expressie na alle sterretjes (*...)
        expr_ctx = ctx.getChild(amount_of_dereferences)  # Dit kan een ID of een andere expressie zijn
        expr_node = self.visit(expr_ctx)

        # Controle of het een pointer-type is (indien mogelijk)
        if isinstance(expr_node, IdentifierNode):
            self.check_identifier_defined(expr_node, ctx.start.line, ctx.start.column)

            # Check local symbol table
            symbol_table = self.symbol_tables[self.current_function]
            is_pointer = expr_node.value in symbol_table.symbols and symbol_table.symbols[expr_node.value].endswith("*")

            if not is_pointer and "global" in self.symbol_tables:
                global_table = self.symbol_tables["global"]
                is_pointer = expr_node.value in global_table.symbols and global_table.symbols[expr_node.value].endswith(
                    "*")

            if not is_pointer:
                print(f"[ Error ] line {ctx.start.line}, position {ctx.start.column}: "
                      f"expression '{expr_node.value}' is not a pointer")
                raise Exception("Dereferencing non-pointer expression")

        return DereferenceOfNode(expr_node, amount_of_dereferences)

    # ------------------------------------------------
    # Op-helper: check pointer compatibility
    # ------------------------------------------------
    def check_operation_pointer_compatibility(self, op, lt, rt, line, pos):
        if not lt or not rt:
            return

        baseL, plL = self.split_base_and_pointerlevel(lt)
        baseR, plR = self.split_base_and_pointerlevel(rt)

        if plL == 0 and plR == 0:
            return

        if op in ['+', '-']:
            if plL > 0 and plR > 0:
                if op == '+':
                    print(f"[ Error ] line {line}, position {pos}: Invalid pointer operation: {lt} {op} {rt}")
                    raise Exception("Invalid pointer + pointer operation")
                else:
                    if baseL != baseR or plL != plR:
                        print(f"[ Error ] line {line}, position {pos}: Invalid pointer operation: {lt} {op} {rt}")
                        raise Exception("Invalid pointer - pointer with different pointer types")
                return

            if plL > 0 and plR == 0:
                if baseR not in ('int', 'char') or plR != 0:
                    print(f"[ Error ] line {line}, position {pos}: Invalid pointer operation: {lt} {op} {rt}")
                    raise Exception("Invalid pointer arithmetic with non-integer type")
                return
            if plR > 0 and plL == 0:
                if baseL not in ('int', 'char') or plL != 0:
                    print(f"[ Error ] line {line}, position {pos}: Invalid pointer operation: {lt} {op} {rt}")
                    raise Exception("Invalid pointer arithmetic with non-integer type")
                return

            print(f"[ Error ] line {line}, position {pos}: Invalid pointer operation: {lt} {op} {rt}")
            raise Exception("Invalid pointer arithmetic")

        if op in ['*', '/', '%']:
            if plL > 0 or plR > 0:
                print(f"[ Error ] line {line}, position {pos}: Invalid pointer operation: {lt} {op} {rt}")
                raise Exception("Invalid pointer arithmetic: cannot *, /, of % op pointers")
            return

        # Voor shifts << >>
        if op in ['<<', '>>']:
            if plL > 0 or plR > 0:
                print(f"[ Error ] line {line}, position {pos}: Invalid pointer operation: {lt} {op} {rt}")
                raise Exception("Invalid pointer shift operation")
            return

        # Voor bitwise & | ^
        if op in ['&', '|', '^']:
            if plL > 0 or plR > 0:
                print(f"[ Error ] line {line}, position {pos}: Invalid pointer operation: {lt} {op} {rt}")
                raise Exception("Invalid pointer bitwise operation")
            return

        # Voor && ||
        if op in ['&&', '||']:
            return

    # ------------------------------------------------
    # Conditional visitor
    # ------------------------------------------------
    def visitCondition(self, ctx: GrammarParser.ConditionContext):
        return self.visit(ctx.expr())

    # ------------------------------------------------
    # Expression Visitors (AddSub, MulDiv, etc.)
    # ------------------------------------------------

    def visitAddSub(self, ctx: GrammarParser.AddSubContext):
        line = ctx.start.line
        pos = ctx.start.column

        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))

        op = ctx.getChild(1).getText()

        # type-check
        lt = self.infer_type(left)
        rt = self.infer_type(right)

        self.check_operation_pointer_compatibility(op, lt, rt, line, pos)

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            left, right = self.process_cast_and_fold(left, right)
            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                op = ctx.getChild(1).getText()
                if op == '+':
                    node = LiteralNode(left.value + right.value)
                else:
                    node = LiteralNode(left.value - right.value)

        if node is None:
            node = AddSubNode(ctx.getChild(1).getText(), left, right)
        return node

    def visitMulDiv(self, ctx: GrammarParser.MulDivContext):
        line = ctx.start.line
        pos = ctx.start.column

        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        op = ctx.getChild(1).getText()

        # pointer-check
        lt = self.infer_type(left)
        rt = self.infer_type(right)
        self.check_operation_pointer_compatibility(op, lt, rt, line, pos)

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            left, right = self.process_cast_and_fold(left, right)
            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                if op == '*':
                    node = LiteralNode(left.value * right.value)
                elif op == '%':
                    node = LiteralNode(left.value % right.value)
                elif op == '/':
                    if right.value != 0:
                        # Let op: integer division
                        node = LiteralNode(left.value // right.value)
                    else:
                        print(f"[ Error ] line {line}, position {pos}: division by zero not allowed.")
                        raise Exception("Division by zero")

        if node is None:
            node = MulDivNode(op, left, right)

        # Check for ambiguity for typedef pointers
        if left.value in self.typedefs:
            # return declaration of the typedef
            typedef_declaration = self.typedefs[left.value]
            type_node = TypeNode(left.value + "*")
            id_node = right
            st = self.symbol_tables[self.current_function]
            st.define_symbol(id_node.value, type_node.value, ctx.start.line, ctx.start.column)
            node = DeclarationNode(type_node, id_node)


        return node

    def visitParens(self, ctx: GrammarParser.ParensContext):
        child = self.visit(ctx.expr())
        node = None
        if self.folding:
            (child,) = self.process_cast_and_fold(child)
            node = child
        if node is None:
            node = ParensNode(child)
        return node

    def visitUnary(self, ctx: GrammarParser.UnaryContext):
        child = self.visit(ctx.expr())
        op = ctx.getChild(0).getText()
        node = None

        if self.folding:
            (child,) = self.process_cast_and_fold(child)
            if isinstance(child, LiteralNode):
                if op == '-':
                    node = LiteralNode(-child.value)
                elif op == '~':
                    node = LiteralNode(~child.value)
                elif op == '!':
                    node = LiteralNode(1 if not child.value else 0)  # Ensure boolean result is 0 or 1
                elif op == '+':  # Handle unary plus as well
                    node = child  # Unary plus doesn't change the value
                else:
                    # Fallback for other operators
                    node = UnaryNode(op, child)

        # If we couldn't fold the expression or folding is disabled
        if node is None:
            node = UnaryNode(op, child)

        return node

    def visitRelational(self, ctx: GrammarParser.RelationalContext):
        line = ctx.start.line
        pos = ctx.start.column

        left = self.visit(ctx.getChild(0))
        right = self.visit(ctx.getChild(2))
        op = ctx.getChild(1).getText()

        lt = self.infer_type(left)
        rt = self.infer_type(right)

        # Hoewel pointervergelijkingen in C deels mogen (bv. ==, !=, <, >),
        # kun je hier ook extra checks doen. Voor nu laten we het basis-check:
        # unify de types, maar als er pointers zijn en je doet < of >, is dat
        # in C ook niet per se altijd geldig (maar sommige compilers laten het toe).
        # Je kunt hier streng zijn en error geven voor <, > tussen pointers.
        # Voor de demo roepen we de basis-check niet aan, want relational is iets anders
        # en we willen geen pointer + pointer. Desgewenst kun je hier extra pointer-checks doen.

        left, right = self.unify_types(left, right)

        # Dit checkt of de identifiers gedefinieerd zijn maar ook of ze const zijn.
        if isinstance(left, IdentifierNode):
            self.check_identifier_defined(left, line, pos)
        if isinstance(right, IdentifierNode):
            self.check_identifier_defined(right, line, pos)

        node = None
        if self.folding:
            left, right = self.process_cast_and_fold(left, right)
            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                if op == '<':
                    node = LiteralNode(left.value < right.value)
                elif op == '>':
                    node = LiteralNode(left.value > right.value)
                elif op == '<=':
                    node = LiteralNode(left.value <= right.value)
                elif op == '>=':
                    node = LiteralNode(left.value >= right.value)
                elif op == '==':
                    node = LiteralNode(left.value == right.value)
                elif op == '!=':
                    node = LiteralNode(left.value != right.value)
        if node is None:
            node = RelationalNode(op, left, right)
        return node

    def visitAndOr(self, ctx: GrammarParser.AndOrContext):
        line = ctx.start.line
        pos = ctx.start.column

        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        op = ctx.getChild(1).getText()

        lt = self.infer_type(left)
        rt = self.infer_type(right)
        # Voor logisch && en || laten we pointer als 'boolean' toe,
        # dus we doen hier geen harde error. Als je strenger wilt zijn, kun je hier
        # een check invoegen.

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            left, right = self.process_cast_and_fold(left, right)
            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                if op == '&&':
                    node = LiteralNode(1 if left.value and right.value else 0)
                else:
                    node = LiteralNode(1 if left.value or right.value else 0)
        if node is None:
            node = AndOrNode(op, left, right)
        return node

    def visitShift(self, ctx: GrammarParser.ShiftContext):
        line = ctx.start.line
        pos = ctx.start.column

        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        op = ctx.getChild(1).getText()

        lt = self.infer_type(left)
        rt = self.infer_type(right)
        self.check_operation_pointer_compatibility(op, lt, rt, line, pos)

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            left, right = self.process_cast_and_fold(left, right)
            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                if op == '<<':
                    node = LiteralNode(left.value << right.value)
                else:
                    node = LiteralNode(left.value >> right.value)
        if node is None:
            node = ShiftNode(op, left, right)
        self.ast = node
        return node

    def visitBitwise(self, ctx: GrammarParser.BitwiseContext):
        line = ctx.start.line
        pos = ctx.start.column

        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        op = ctx.getChild(1).getText()

        lt = self.infer_type(left)
        rt = self.infer_type(right)
        self.check_operation_pointer_compatibility(op, lt, rt, line, pos)

        left, right = self.unify_types(left, right)

        node = None
        if self.folding:
            left, right = self.process_cast_and_fold(left, right)
            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                if op == '&':
                    node = LiteralNode(left.value & right.value)
                elif op == '|':
                    node = LiteralNode(left.value | right.value)
                elif op == '^':
                    node = LiteralNode(left.value ^ right.value)
        if node is None:
            node = BitwiseNode(op, left, right)
        self.ast = node
        return node

    # ------------------------------------------------
    # Array Access Node
    # ------------------------------------------------

    def visitSimpleAssignment(self, ctx: GrammarParser.SimpleAssignmentContext):
        line = ctx.start.line
        pos = ctx.start.column

        identifier_node = IdentifierNode(ctx.ID().getText())
        identifier_type = self.infer_type(identifier_node)
        self.check_identifier_defined(identifier_node, line, pos)
        self.check_constness_identifier(identifier_node, line, pos)

        # Collect array indices
        array_indices = []
        i = 1
        while i < ctx.getChildCount():
            if ctx.getChild(i).getText() == '[':
                idx_expr = self.visit(ctx.getChild(i + 1))  # expr inside brackets
                array_indices.append(idx_expr)
                i += 3
            else:
                break

        right_expr = self.visit(ctx.getChild(i + 1))  # after '='
        self.current_expr_node = right_expr  # Set current expression node for pointer checks

        if isinstance(right_expr, IdentifierNode):
            self.check_identifier_defined(right_expr, line, pos)

            # Check for array-to-pointer conversion
            id_type = self.infer_type(identifier_node)
            expr_name = right_expr.value
            expr_type = self.get_symbol_type_for_id(expr_name)

            # If we're assigning an array to a pointer (e.g., int* p = nums)
            if id_type and '*' in id_type and '[' in expr_type:
                # Create an implicit array to pointer conversion (nums -> &nums[0])
                base_type, dims = parse_array_type(expr_type)
                if dims:  # If it's actually an array
                    array_access = ArrayAccessNode(
                        IdentifierNode(expr_name),
                        [LiteralNode(0)]  # Index 0 for the first element
                    )
                    right_expr = AddressOfNode(array_access)

        # Suppose 'matrix' is stored as 'int[2][3]'
        full_type = self.get_symbol_type_for_id(identifier_node.value)
        if array_indices:
            # e.g. matrix[0][0], so we have 2 indices
            final_type = get_array_element_type(full_type, len(array_indices))

            if full_type.endswith('*'):
                base_type, pointer_level = self.split_base_and_pointerlevel(full_type)
                if len(array_indices) == 1 and pointer_level >= 1:
                    final_type = base_type  # elementtype is bv. 'int'
                    # bouw de ArrayAccessNode gewoon verder
                    return ArrayAccessNode(identifier_node, array_indices)

            if final_type is None:
                # Check if the type is a pointer to an array
                if not self.pointer_to_array[identifier_node.value]:
                    print(f"[ Error ] line {line}, position {pos}: invalid indexing for type '{full_type}'.")
                    raise Exception("Indexing mismatch")

            # unify final_type with right_expr

            #als rightexpr een een expression is (met array acces) perform dit dan
            # e.g. matrix[0][0] = x[0] + y[0]



            right_type = self.infer_type(right_expr)
            # e.g. if final_type='int' and right_type='float', we cast
            if final_type in self.type_ranks and right_type in self.type_ranks:
                if self.type_ranks[right_type] < self.type_ranks[final_type]:
                    right_expr = CastNode(TypeNode(final_type), right_expr)
                elif self.type_ranks[right_type] > self.type_ranks[final_type]:
                    right_expr = CastNode(TypeNode(final_type), right_expr)
            else:
                # pointer or mismatch?
                # do an error or fallback
                array_name = self.pointer_to_array[identifier_node.value]
                if array_name:
                    pass

                pass

            # Build array access node
            array_access_node = ArrayAccessNode(identifier_node, array_indices)
            return SimpleAssignmentNode(array_access_node, right_expr)

        else:
            # no indexing => unify the entire type
            # e.g. 'int x = something'
            right_type = self.infer_type(right_expr)
            self.check_pointer_compatibility(full_type, right_type, line, pos)
            if full_type in self.type_ranks and right_type in self.type_ranks:
                if self.type_ranks[right_type] < self.type_ranks[full_type]:
                    right_expr = CastNode(TypeNode(full_type), right_expr)
                elif self.type_ranks[right_type] > self.type_ranks[full_type]:
                    right_expr = CastNode(TypeNode(full_type), right_expr)

            return SimpleAssignmentNode(identifier_node, right_expr)

    def visitArrayAccess(self, ctx: GrammarParser.ArrayAccessContext):
        line = ctx.start.line
        pos = ctx.start.column

        identifier_node = IdentifierNode(ctx.ID().getText())
        self.check_identifier_defined(identifier_node, line, pos)

        array_indices = []
        i = 1
        while i < ctx.getChildCount():
            if ctx.getChild(i).getText() == '[':
                idx_expr = self.visit(ctx.getChild(i + 1))
                array_indices.append(idx_expr)
                i += 3
            else:
                break

        # Suppose 'matrix' is stored as 'int[2][3]'
        full_type = self.get_symbol_type_for_id(identifier_node.value)

        if full_type.endswith('*'):
            base_type, pointer_level = self.split_base_and_pointerlevel(full_type)
            if len(array_indices) == 1 and pointer_level >= 1:
                final_type = base_type  # elementtype is bv. 'int'
                # bouw de ArrayAccessNode gewoon verder
                return ArrayAccessNode(identifier_node, array_indices)

        if array_indices:
            final_type = get_array_element_type(full_type, len(array_indices))
            if final_type is None:
                print(f"[ Error ] line {line}, position {pos}: invalid indexing for type '{full_type}'.")
                raise Exception("Indexing mismatch")

            array_access_node = ArrayAccessNode(identifier_node, array_indices)
            return array_access_node

    # ------------------------------------------------
    # Dereference assignment
    # ------------------------------------------------

    def visitDereferenceAssignment(self, ctx: GrammarParser.DereferenceAssignmentContext):
        line = ctx.start.line
        pos = ctx.start.column

        id_node = IdentifierNode(ctx.ID().getText())
        self.check_identifier_defined(id_node, line, pos)

        var_type = self.get_symbol_type_for_id(id_node.value)
        if not var_type.endswith("*"):
            print(f"[ Error ] line {line}, position {pos}: variable '{id_node.value}' is not a pointer")
            raise Exception("Dereferencing non-pointer variable")

        amount_of_dereferences = 0
        while ctx.getChild(amount_of_dereferences).getText() == '*':
            amount_of_dereferences += 1

        pointed_type = var_type[:-1].strip()
        if "const" in pointed_type:
            print(f"[ Error ] line {line}, position {pos}: assignment to read-only location '*{id_node.value}'")
            raise Exception("Assignment to read-only location")
        if pointed_type in self.typedefs:
            pointed_type = self.typedefs[pointed_type].type_node.value

        star_node = DereferenceOfNode(id_node, amount_of_dereferences)
        right_expr = self.visit(ctx.expr())

        # Check type compatibility
        expr_type = self.infer_type(right_expr)
        if expr_type:
            if pointed_type in self.type_ranks and expr_type in self.type_ranks:
                if self.type_ranks[expr_type] != self.type_ranks[pointed_type]:
                    right_expr = CastNode(TypeNode(pointed_type), right_expr)
            else:
                base_expr, pl_expr = self.split_base_and_pointerlevel(expr_type)
                base_pointed, pl_pointed = self.split_base_and_pointerlevel(pointed_type)
                # Check if the base types are compatible via typedef
                if base_pointed in self.typedefs:
                    base_pointed = self.typedefs[base_pointed].type_node.value

                if base_expr != base_pointed or pl_expr != pl_pointed:
                    print(f"[ Error ] line {line}, position {pos}: "
                          f"type mismatch in assignment to dereferenced pointer: "
                          f"cannot assign '{expr_type}' to '{pointed_type}'")
                    raise Exception("Type mismatch in dereference assignment")

        return DereferenceAssignmentNode(star_node, right_expr)

    # ------------------------------------------------
    # Compoundassignment
    # ------------------------------------------------
    def visitCompoundAssignment(self, ctx: GrammarParser.CompoundAssignmentContext):
        line = ctx.start.line
        pos = ctx.start.column

        # Retrieve the identifier (variable being assigned to)
        identifier_node = IdentifierNode(ctx.ID().getText())
        identifier_type = self.infer_type(identifier_node)
        self.check_identifier_defined(identifier_node, line, pos)
        self.check_constness_identifier(identifier_node, line, pos)

        # Collect array indices (if any)
        array_indices = []
        i = 1
        while i < ctx.getChildCount():
            if ctx.getChild(i).getText() == '[':
                idx_expr = self.visit(ctx.getChild(i + 1))  # expr inside brackets
                array_indices.append(idx_expr)
                i += 3
            else:
                break

        # The right expression (after '=')
        right_expr = self.visit(ctx.getChild(i + 1))  # After '='
        self.current_expr_node = right_expr  # Set current expression node for pointer checks

        Cop = ctx.getChild(i).getText()
        op = ctx.getChild(i).getText()[0]

        if not array_indices:
            if Cop == '+=':
                right_expr = AddSubNode(op, identifier_node, right_expr)
            elif Cop == '-=':
                right_expr = AddSubNode(op, identifier_node, right_expr)
            elif Cop == '*=':
                right_expr = MulDivNode(op, identifier_node, right_expr)
            elif Cop == '/=':
                right_expr = MulDivNode(op, identifier_node, right_expr)
            else:
                raise Exception(f"Unsupported compound assignment operator: {Cop}")

        if array_indices:
            array_access_node = ArrayAccessNode(identifier_node, array_indices)
            if Cop == '+=':
                right_expr = AddSubNode(op, array_access_node, right_expr)
            elif Cop == '-=':
                right_expr = AddSubNode(op, array_access_node, right_expr)
            elif Cop == '*=':
                right_expr = MulDivNode(op, array_access_node, right_expr)
            elif Cop == '/=':
                right_expr = MulDivNode(op, array_access_node, right_expr)
            else:
                raise Exception(f"Unsupported compound assignment operator: {Cop}")

            # Handle array access and indexing
            final_type = get_array_element_type(self.get_symbol_type_for_id(identifier_node.value), len(array_indices))
            if final_type is None:
                print(f"[ Error ] line {line}, position {pos}: invalid indexing for type.")
                raise Exception("Indexing mismatch")

            right_type = self.infer_type(right_expr)
            if right_type != final_type:
                right_expr = CastNode(final_type, right_expr)

            return SimpleAssignmentNode(array_access_node, right_expr)
        else:
            return SimpleAssignmentNode(identifier_node, right_expr)

    # ------------------------------------------------
    # Declaration & Definition
    # ------------------------------------------------

    def visitDefinition(self, ctx: GrammarParser.DefinitionContext):
        dec_node = self.visit(ctx.getChild(0))  # DeclarationNode (e.g. type_node, id_node)
        expr_node = self.visit(ctx.getChild(2))  # Original expression or initializer from CST

        line = ctx.start.line
        pos = ctx.start.column
        declared_type_str = dec_node.type.value  # e.g., "char*", "int[5]"

        # Get the original text of the RHS from the CST for more accurate messages
        original_rhs_cst_node = ctx.getChild(2)
        original_rhs_text_for_messages = original_rhs_cst_node.getText()

        # --- AST Transformation Logic ---

        # Case 1: RHS is an array identifier, and LHS is a pointer (e.g., int* p = arr;)
        # This implicitly converts 'arr' to '&arr[0]'
        if isinstance(expr_node, IdentifierNode):
            rhs_var_name = expr_node.value
            # Ensure identifier is defined before trying to get its type
            self.check_identifier_defined(expr_node, line, pos)  # Check if rhs_var_name is defined
            rhs_var_type = self.get_symbol_type_for_id(rhs_var_name)

            if rhs_var_type and '*' in declared_type_str and '[' in rhs_var_type:
                # LHS is pointer, RHS is array. Convert RHS from 'arr' to '&arr[0]'
                base_type_rhs, dims_rhs = parse_array_type(rhs_var_type)
                if dims_rhs:  # It is indeed an array
                    array_access = ArrayAccessNode(
                        IdentifierNode(rhs_var_name),  # AST node for array name
                        [LiteralNode(0)]  # AST node for index 0
                    )
                    expr_node = AddressOfNode(array_access)  # expr_node is now &arr[0]
                    print(f"[ Info ] line {line}, pos {pos}: Implicitly converting array '{rhs_var_name}' to pointer "
                          f"('&{rhs_var_name}[0]') for assignment to '{declared_type_str}'.")
                    # self.pointer_to_array is for other tracking, keep if needed for other logic
                    self.pointer_to_array[dec_node.identifier.value] = rhs_var_name


        # Case 2: RHS is &array_identifier, and LHS is a pointer to array's base type (e.g. char* c = &x_array;)
        # This transforms '&x_array' to '&x_array[0]'
        elif isinstance(expr_node, AddressOfNode) and \
                len(expr_node.child_nodes) == 1 and \
                isinstance(expr_node.child_nodes[0], IdentifierNode):

            addressed_identifier_node = expr_node.child_nodes[0]
            addressed_var_name = addressed_identifier_node.value
            # Ensure identifier is defined
            self.check_identifier_defined(addressed_identifier_node, line, pos)
            addressed_var_type = self.get_symbol_type_for_id(addressed_var_name)  # Type of x in &x

            if addressed_var_type and '[' in addressed_var_type:  # If x is an array (e.g., "char[2]")
                # LHS is declared_type_str (e.g., "char*")
                # RHS is &x where x is an array (addressed_var_type, e.g., "char[2]")

                base_decl, pl_decl = self.split_base_and_pointerlevel(declared_type_str)
                ultimate_base_of_array, dims_of_array = parse_array_type(addressed_var_type)

                # If LHS is T* (pl_decl=1) and array x is of type T[N...] (ultimate_base_of_array = T)
                if pl_decl == 1 and base_decl == ultimate_base_of_array:
                    array_access = ArrayAccessNode(
                        IdentifierNode(addressed_var_name),  # AST node for array name
                        [LiteralNode(0)]  # AST node for index 0
                    )
                    expr_node = AddressOfNode(array_access)  # expr_node is now &x_array[0]
                    print(f"[ Info ] line {line}, pos {pos}: Transforming RHS '{original_rhs_text_for_messages}' "
                          f"to '&{addressed_var_name}[0]' for assignment to '{declared_type_str}'.")

        # --- End of AST Transformation Logic ---

        # Set self.current_expr_node to the (potentially transformed) expr_node.
        # This is used by check_pointer_compatibility for the NULL pointer check (0 assigned to pointer).
        self.current_expr_node = expr_node

        declared_type_is_const = False
        if declared_type_str.startswith("const "):
            declared_type_is_const = True
            # declared_type_str_no_const = declared_type_str.replace("const ", "", 1) # Use this for type rank if needed
            if self.current_function is not None:  # Should always be true here unless global
                # Ensure expr_node can be evaluated to a constant value if LHS is const
                # This part is for `const int c = 10;`
                # If expr_node is a LiteralNode or can be folded to one.
                constant_value = None
                if isinstance(expr_node, LiteralNode):
                    constant_value = expr_node.value
                # Add more complex constant folding if necessary here to determine constant_value
                # For now, we assume direct literal or already folded.

                if constant_value is not None:
                    st = self.symbol_tables[self.current_function]
                    st.define_constant(dec_node.identifier.value, constant_value)
                # else: if const is declared but not init with compile-time const, it's an error or non-const for symbol table logic

        # Infer the type of the (potentially transformed) right-hand side expression
        expr_type = self.infer_type(expr_node)

        # Array initialization logic (e.g. char x[] = "abc"; int arr[] = {1,2,3}; )
        # This needs to use the potentially transformed expr_node.
        base_t_decl, dims_decl = parse_array_type(declared_type_str)

        if dims_decl and dims_decl[0] == 0 and isinstance(expr_node, ArrayNode):  # e.g. int arr[] = {1,2,3}
            dims_decl[0] = len(expr_node.child_nodes)  # Update inferred dimension
            # Reconstruct type string for symbol table and TypeNode
            new_type_str_for_array = base_t_decl + "".join(f"[{d if d != 0 else ''}]" for d in dims_decl)
            dec_node.type.value = new_type_str_for_array
            if self.current_function is not None:
                self.symbol_tables[self.current_function].symbols[dec_node.identifier.value] = new_type_str_for_array

        # Check for assigning string literal to a single char (e.g. char c = "too long";)
        if (base_t_decl == 'char' and not dims_decl and  # LHS is single 'char'
                isinstance(expr_node, LiteralNode) and isinstance(expr_node.value, str) and
                len(expr_node.value) != 1 and not (len(expr_node.value) == 2 and expr_node.value.startswith('\\'))
        # allow 'a', not "a" or "ab"
        ):  # Also check for character literals like '\n' which are length 1 after processing
            processed_literal = process_string_literal(expr_node.value)  # Handles escape sequences
            if len(processed_literal) > 1:
                print(
                    f"[ Error ] line {line}, pos {pos}: cannot assign string literal or multi-character constant to a single 'char'")
                raise Exception("Invalid initialization: string/multi-char to char")

        # Special case: assignment of a string literal to a char array (e.g., char s[] = "hello";)
        if base_t_decl == 'char' and isinstance(expr_node, LiteralNode) and isinstance(expr_node.value,
                                                                                       str) and dims_decl:
            str_val = expr_node.value  # Original string literal "hello"
            expected_size_with_null = len(str_val) + 1

            if len(dims_decl) == 1 and dims_decl[0] == 0:  # char s[] = "hello";
                # Infer size from string literal
                new_type_str = f"char[{expected_size_with_null}]"
                dec_node.type.value = new_type_str
                if self.current_function is not None:
                    st = self.symbol_tables[self.current_function]
                    st.symbols[dec_node.identifier.value] = new_type_str
                dims_decl[0] = expected_size_with_null  # Update local dims_decl for consistency
            else:  # char s[N] = "hello";
                declared_size = dims_decl[0]
                if declared_size < len(str_val):  # Not enough space for string without null
                    print(
                        f"[ Error ] line {line}, pos {pos}: string initializer too long for char array '{dec_node.identifier.value}'. "
                        f"Declared size {declared_size}, string length {len(str_val)} (excluding null).")
                    raise Exception("Array initializer (string) too long")
                if declared_size == len(str_val):  # char s[3] = "abc"; no space for null
                    print(
                        f"[ Warning ] line {line}, pos {pos}: string initializer for char array '{dec_node.identifier.value}' "
                        f"does not leave space for the null terminator.")
                # If declared_size > len(str_val), it's fine, rest is 0-initialized by C standard (here, just means string fits)

            # Convert the string literal into an ArrayNode for AST consistency if other arrays use ArrayNode
            array_node_for_string = ArrayNode()
            for ch_char_val in str_val:  # Iterate over characters of the string
                array_node_for_string.append_child(LiteralNode(ch_char_val))  # Store as char, not int
            if dims_decl[0] > len(str_val):  # Add null terminator if space or if implicitly sized
                array_node_for_string.append_child(LiteralNode('\0'))  # Store as char
            expr_node = array_node_for_string
            # Update expr_type if it was 'char*' before, now it's more like an array initializer
            expr_type = self.infer_type(expr_node)  # Re-infer after changing expr_node

        elif dims_decl:  # LHS is an array, and RHS is an initializer list (e.g. int arr[] = {1,2,3};)
            if isinstance(expr_node, ArrayNode):
                # check_array_initializer might need self as an argument if it uses self.type_ranks etc.
                check_array_initializer(expr_node, base_t_decl, dims_decl, self, line, pos)
            elif not declared_type_is_const:  # Allow const int x; but not int x[]; without initializer
                # If it's an array declaration, it needs an initializer unless it's extern or a function parameter
                # For local/global definitions, an initializer is generally expected or it's uninitialized.
                # For this context (DefinitionNode), an initializer is present by grammar rule `declaration '=' expr`.
                # This `else` might be for cases where expr_node is not an ArrayNode but should be.
                # e.g. int x[2] = y; (where y is not an array initializer) - this should be a type error
                # This part is complex and depends on how flexible you want assignments to arrays to be.
                # Standard C doesn't allow direct assignment to array identifiers post-initialization.
                # During initialization, an initializer list or compatible type (like string for char array) is needed.
                if not (base_t_decl == 'char' and isinstance(expr_node, LiteralNode) and isinstance(expr_node.value,
                                                                                                    str)):  # already handled
                    print(f"[ Error ] line {line}, pos {pos}: array definition for '{dec_node.identifier.value}' "
                          f"requires a brace-enclosed initializer list or compatible string literal for char arrays.")
                    raise Exception("Array definition mismatch: requires initializer list")

        # Final pointer compatibility check and type unification for non-pointers
        self.check_pointer_compatibility(declared_type_str, expr_type, line, pos)

        if declared_type_str and expr_type and not dims_decl and \
                not ('*' in declared_type_str or '*' in expr_type):  # If both are non-pointer, non-array scalar types
            declared_rank = self.type_ranks.get(base_t_decl, -1)  # Use base_t_decl from parse_array_type
            expr_base_t, expr_dims = parse_array_type(expr_type)
            expr_rank = self.type_ranks.get(expr_base_t, -1)

            if declared_rank != -1 and expr_rank != -1:  # Both are known scalar types
                # Perform type casting if ranks differ
                # Note: C standard performs "usual arithmetic conversions". This is a simplified rank-based cast.
                # If declared_type is float and expr_type is int, expr_node is cast to float.
                # If declared_type is int and expr_type is float, expr_node is cast to int (truncation).
                if expr_rank < declared_rank:  # Promote expr_node to declared_type
                    if not isinstance(expr_node, CastNode) or expr_node.type.value != declared_type_str:
                        expr_node = CastNode(TypeNode(declared_type_str), expr_node)
                elif expr_rank > declared_rank:  # Demote/Cast expr_node to declared_type
                    if not isinstance(expr_node, CastNode) or expr_node.type.value != declared_type_str:
                        expr_node = CastNode(TypeNode(declared_type_str), expr_node)

        if self.folding and isinstance(expr_node, CastNode):
            expr_node = self.cast_to_literal(expr_node)

        return DefinitionNode(dec_node, expr_node)

    def visitDeclaration(self, ctx: GrammarParser.DeclarationContext):
        """
        E.g.:
          int x
          float matrix[3][4]
        We'll build a DeclarationNode(TypeNode(...), IdentifierNode(...))
        and store them in the symbol table.
        """
        line = ctx.start.line
        pos = ctx.start.column

        # Detect if it's 'const'
        is_const = (ctx.getChild(0).getText() == 'const')
        offset = 1 if is_const else 0

        # Next child is the type
        type_ctx = ctx.getChild(offset)
        type_node = self.visit(type_ctx)
        id_or_const_ctx = ctx.getChild(offset + 1)
        # check if type exists
        doesTypeExist(type_node.value, self)

        if is_const:
            type_node.value = 'const ' + type_node.value
            id_node = self.visitConst(id_or_const_ctx)
        else:
            # Might be ID
            id_node = IdentifierNode(id_or_const_ctx.getText())

        # Now handle repeated `[ expr? ]` for arrays
        # The grammar: declaration : (const)? type ID ('[' expr? ']')*
        # So after offset+2, we may have multiple bracket pairs
        child_idx = offset + 2
        array_dimensions = []
        while child_idx < ctx.getChildCount():
            if ctx.getChild(child_idx).getText() == '[':
                expr_node = None
                if ctx.getChild(child_idx + 1).getText() != ']':
                    expr_node = self.visit(ctx.getChild(child_idx + 1))
                child_idx += 2
                child_idx += 1
                array_dimensions.append(expr_node)
            else:
                break

        if array_dimensions:
            # Build the dimension string
            dim_str = "".join("[" + (str(dim.value) if dim else "") + "]" for dim in array_dimensions)
            type_node.value += dim_str

        # Symbol table: store
        if self.current_function is not None:
            st = self.symbol_tables[self.current_function]
            st.define_symbol(id_node.value, type_node.value, line, pos)
        else:
            self.check_identifier_defined(id_node, line, pos)

        return DeclarationNode(type_node, id_node)

    def visitType(self, ctx: GrammarParser.TypeContext):
        original_type_name = ctx.getText()

        if original_type_name in self.defines:
            defined_value_node = self.defines[original_type_name]
            if isinstance(defined_value_node, TypeNode):
                return TypeNode(defined_value_node.value)  # Retourneert TypeNode("int")

        return TypeNode(
            original_type_name)  # Retourneert bv. TypeNode("bool") als niet gedefinieerd, of TypeNode("float")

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

    def _strip_qualifiers(self, t: str) -> str:
        """
        Verwijder alle kwalificaties ('const ', 'volatile ', …) uit een type-string.
        """
        QUALIFIERS = ("const ")  # voeg er gerust meer toe

        if not t:
            return t
        for q in QUALIFIERS:
            t = t.replace(q, "")
        return t.strip()

    def _has_const(self, t: str) -> bool:
        return "const" in t.split()

    # ------------------------------------------------------------
    #  check_function_call
    # ------------------------------------------------------------
    def _check_function_call(self,
                             fname: str,
                             arg_nodes: list,
                             line: int,
                             pos: int) -> list:

        entry = self.functions.get(fname)

        # ───── Impliciete declaratie ─────
        if entry is None:
            raise ValueError(f"[Error] line {line}, pos {pos}: "
                             f"function '{fname}' is used but not declared.")

        ret_t, param_ts = entry["signature"]

        # ───── Aantal parameters checken ─────
        if len(arg_nodes) != len(param_ts):
            raise Exception(f"[Error] line {line}, pos {pos}: "
                            f"function '{fname}' expects {len(param_ts)} argument(s) "
                            f"but {len(arg_nodes)} provided")

        # ───── Type-conversies / promoties ─────
        new_args = []
        for idx, (arg, ptype) in enumerate(zip(arg_nodes, param_ts), 1):
            atype = self.infer_type(arg)

            base_ptype = self._strip_qualifiers(ptype)
            base_atype = self._strip_qualifiers(atype)

            # 1. exact gelijk
            if base_ptype == base_atype:
                new_args.append(arg)
                continue

            # 2. numerieke promotie (char->int->float)
            if base_atype in self.type_ranks and base_ptype in self.type_ranks:
                new_args.append(CastNode(TypeNode(ptype), arg))
                continue

            # 3. array-decay  T[] -> T*/const T*
            if '*' in base_ptype and base_atype and '[' in base_atype:
                new_args.append(AddressOfNode(arg))
                continue

            # 4. T* -> const T*  (const toevoegen is oké)
            if base_ptype.startswith(base_atype) and 'const' in ptype:
                new_args.append(arg)
                continue

            raise Exception(f"[Error] line {line}, pos {pos}: "
                            f"type mismatch on arg {idx} when calling '{fname}' "
                            f"('{atype}' given, '{ptype}' required)")

        return new_args

    def _fun_signature(self, return_type_node, args):
        param_types = [p.type.value for p in args] if args else []
        return (return_type_node.value, tuple(param_types))  # hashable

    def check_identifier_defined(self, identifier_node, line, pos):
        if self.current_function is None:
            return False

        var_name = identifier_node.value

        # Zoek naar de symbol table voor de huidige scope
        st = self.symbol_tables.get(self.current_function)
        if st is None:
            print(f"[ Error ] line {line}, position {pos}: "
                  f"Internal error: no symbol table found for scope '{self.current_function}'")
            raise Exception("No symbol table found")

        # Zoek de variabele in de huidige scope en alle parent scopes
        symbol_info = None
        current_st = st

        # Recursief doorzoeken van de scope chain
        while current_st is not None:
            if current_st.is_defined(var_name):
                symbol_info = current_st.symbols[var_name]
                break

            # Ga naar parent scope als die bestaat
            if hasattr(current_st, 'parent'):
                current_st = current_st.parent
            else:
                current_st = None

        if symbol_info is None:
            # Variabele is niet gedefinieerd in de huidige of parent scopes
            print(f"[ Error ] line {line}, position {pos}: "
                  f"use of undefined variable '{var_name}' in scope '{self.current_function}'")
            raise Exception("Undefined variable")

        # Variabele is gevonden, check op type-restricties
        var_type = symbol_info

        return True

    def check_constness_identifier(self, identifier_node, line, pos):
        var_type = self.get_symbol_type_for_id(identifier_node.value)
        var_name = identifier_node.value

        # Als het type "const" bevat, voeren we een extra check uit
        if "const" in var_type:
            # Kijk of het om een pointer gaat
            if "*" in var_type:
                # Split op '*' om te bepalen waar "const" voorkomt
                parts = var_type.split("*")
                # Als er iets na '*' staat en daarin 'const' voorkomt, dan is de pointer constant
                if len(parts) > 1 and "const" in parts[1]:
                    print(f"[ Error ] line {line}, position {pos}: "
                          f"assignment to constant pointer variable '{var_name}' is not allowed")
                    raise Exception("Assignment to constant pointer variable")
                # Anders is het een pointer naar een const waarde, en mag de pointer wel aangepast worden
            else:
                # Niet-pointer, dus de variabele zelf is constant
                print(f"[ Error ] line {line}, position {pos}: "
                      f"assignment to constant variable '{var_name}' is not allowed")
                raise Exception("Assignment to constant variable")

    def get_symbol_type_for_id(self, var_name):
        # Look for var_name in current scope, else go up
        current_st = self.symbol_tables.get(self.current_function)
        while current_st is not None:
            if var_name in current_st.symbols:
                t = current_st.symbols[var_name]
                if t.startswith("struct"):
                    t = t.replace("struct", "").strip()
                elif t.startswith("union"):
                    t = t.replace("union", "").strip()

                return t
            current_st = getattr(current_st, 'parent', None)
        return None

    def split_base_and_pointerlevel(self, type_str):
        if not type_str:
            return None, 0
        type_str = type_str.strip().replace("const ", "")
        pointer_level = 0
        base = []
        for c in type_str:
            if c == '*':
                pointer_level += 1
            else:
                base.append(c)
        base_type = "".join(base).strip()
        return base_type, pointer_level

        # ─────────────────────────────────────────────────────────────────────
        # CSTtoASTTransformer.py   (only the method below changed)
        # ─────────────────────────────────────────────────────────────────────

    def infer_type(self, node):
        """
        Best‑effort guess for C scalar / pointer types.
        """
        # ── literals ──────────────────────────────────────────────────
        if isinstance(node, LiteralNode):
            val = node.value
            if isinstance(val, (int, float)):            # already numeric
                return 'int' if isinstance(val, int) else 'float'

            if isinstance(val, str):
                # numeric text?  try int / float first
                try:
                    int(val)
                    return 'int'
                except ValueError:
                    try:
                        float(val)
                        return 'float'
                    except ValueError:
                        pass

                # one‑character string = char
                if len(val) == 1:
                    return 'char'

                # everything else → C string literal = char *
                return 'char*'

        # ── 2. identifiers ────────────────────────────────────────────
        if isinstance(node, IdentifierNode):
            t = self.get_symbol_type_for_id(node.value)

            if t and '[' in t:
                base, _dims = parse_array_type(t)  # "int[4]"  →  ("int", [4])
                return base + '*'  # ->  "int*"

            return t

        if isinstance(node, ConstNode):
            return self.get_symbol_type_for_id(node.value)

        if isinstance(node, ArrayAccessNode):
            if not (node.child_nodes and len(node.child_nodes) > 1):
                return None  # Ongeldige ArrayAccessNode structuur

            array_variable_node = node.child_nodes[0]

            if not isinstance(array_variable_node, (IdentifierNode, ArrayAccessNode,
                                                    DereferenceOfNode)):  # Kan ook een andere ArrayAccess zijn etc.
                full_array_type = self.infer_type(array_variable_node)
            else:  # Als het een IdentifierNode is
                full_array_type = self.get_symbol_type_for_id(array_variable_node.value)

            if full_array_type:
                #voeg alle literalodes kinderen to aan indices _list node
                indices_list_node = []
                for i in range(1, len(node.child_nodes)):
                    child = node.child_nodes[i]
                    if isinstance(child, LiteralNode):
                        indices_list_node.append(child)
                    elif isinstance(child, ArrayAccessNode):
                        indices_list_node.append(child)
                    elif isinstance(child, DereferenceOfNode):
                        indices_list_node.append(child)
                    else:
                        return None

                if not isinstance(indices_list_node, list):  # Zorg ervoor dat dit een lijst is
                    return None  # Structuur klopt niet

                num_indices_accessed = len(indices_list_node)

                element_type = get_array_element_type(full_array_type, num_indices_accessed)
                return element_type

            return None

        # ── 3. casts, unary, binary, address‑of, dereference, etc. ─────
        #     (unchanged, left here for context)
        if isinstance(node, CastNode):
            cast_type = node.type.value
            return cast_type.replace("const ", "")

        if isinstance(node, (AddSubNode, MulDivNode, PowerNode,
                             AndOrNode, ShiftNode, BitwiseNode)):
            lt = self.infer_type(node.leftChild)
            rt = self.infer_type(node.rightChild)

            return self.richer_type(lt, rt)

        if isinstance(node, RelationalNode):
            return 'int'

        if isinstance(node, UnaryNode):
            op = node.value
            child_t = self.infer_type(node.child)
            return 'int' if op == '!' else child_t

        if isinstance(node, ParensNode) and node.child_nodes:
            return self.infer_type(node.child_nodes[0])

        if isinstance(node, AddressOfNode):
            child_t = self.infer_type(node.child_nodes[0])
            if child_t:
                base, pl = self.split_base_and_pointerlevel(child_t)
                return base + "*" * (pl + 1)

        if isinstance(node, DereferenceOfNode):
            child_t = self.infer_type(node.child_nodes[0])
            if child_t:
                base, pl = self.split_base_and_pointerlevel(child_t)
                amt = getattr(node, 'amount_of_dereferences', 1)
                return base + "*" * max(pl - amt, 0)

        return None

    def richer_type(self, t1, t2):
        if not t1:  return t2
        if not t2:  return t1

        if '*' in t1 and '*' not in t2:
            return t1
        if '*' in t2 and '*' not in t1:
            return t2

        # existing logic
        if '*' in t1 or '*' in t2:
            return t1 if t1 == t2 else None

        r1 = self.type_ranks.get(t1, -1)
        r2 = self.type_ranks.get(t2, -1)
        return t1 if r1 >= r2 else t2

    def unify_types(self, left_node, right_node):
        lt = self.infer_type(left_node)
        rt = self.infer_type(right_node)
        if not lt or not rt:
            return left_node, right_node
        # promote char -> int
        if lt == 'char':
            left_node = CastNode(TypeNode('int'), left_node)
            lt = 'int'
        if rt == 'char':
            right_node = CastNode(TypeNode('int'), right_node)
            rt = 'int'
        if ('*' not in lt) and ('*' not in rt):
            r1 = self.type_ranks.get(lt, -1)
            r2 = self.type_ranks.get(rt, -1)
            if r1 < r2:
                left_node = CastNode(TypeNode(rt), left_node)
            elif r1 > r2:
                right_node = CastNode(TypeNode(lt), right_node)
        return left_node, right_node

    def process_cast_and_fold(self, *nodes):
        processed = []
        for n in nodes:
            if n:
                n = self.replace_with_constant(n)
                n = self.cast_to_literal(n)
                n = self.const_to_literal(n)
                processed.append(n)
        return tuple(processed)

    def parse_literal(self, text):
        try:
            return int(text)
        except ValueError:
            pass
        try:
            return float(text)
        except ValueError:
            pass
        # mogelijk char literal of een andere string
        return text

    def change_type(self, node, new_type):
        if isinstance(node, LiteralNode):
            new_val = self.parse_literal(node.value)
            if new_type == 'char':
                if isinstance(new_val, int):
                    new_val = chr(new_val)
                else:
                    # best effort
                    pass
            elif new_type == 'int':
                try:
                    if isinstance(new_val, str):
                        if len(new_val) != 1:
                            raise Exception("Trying to cast string of len > 1 to int")
                        new_val = ord(new_val)
                    else:
                        new_val = int(new_val)
                except ValueError:
                    new_val = 0
            elif new_type == 'float':
                try:
                    new_val = float(new_val)
                except ValueError:
                    new_val = 0.0
            # check typedefs
            elif new_type in self.typedefs:
                new_new_type = self.typedefs[new_type].type_node.value
                self.change_type(node, new_new_type)
                return node

            node.value = new_val
        elif isinstance(node, CastNode):
            node.type.value = new_type
        return node

    def cast_to_literal(self, node):
        while isinstance(node, CastNode) and isinstance(node.child_nodes[1], CastNode):
            node = node.child_nodes[1]
        if isinstance(node, CastNode) and isinstance(node.child_nodes[1], LiteralNode):
            literal_node = node.child_nodes[1]
            cast_type = node.child_nodes[0].value
            return self.change_type(literal_node, cast_type)
        return node

    def const_to_literal(self, node):
        if isinstance(node, ConstNode):
            # We can transform it to a literal if we know its value
            symbol_table = self.symbol_tables[self.current_function]
            val = symbol_table.get_constant(node.value)
            if val is not None:
                return LiteralNode(val)
        return node

    def check_pointer_compatibility(self, declared_type, expr_type, line, pos):
        if not declared_type or not expr_type:
            return

        # Special case: NULL pointer assignment (integer 0 to pointer)
        if ('*' in declared_type and expr_type == 'int' and
                hasattr(self, 'current_expr_node') and
                isinstance(self.current_expr_node, LiteralNode) and
                self.current_expr_node.value == 0):
            return

        base_decl, pl_decl = self.split_base_and_pointerlevel(declared_type)
        base_expr_orig, pl_expr = self.split_base_and_pointerlevel(expr_type)

        if pl_decl == 0 and pl_expr == 0:  # Neither are pointers
            # This function primarily deals with pointer compatibility.
            # Non-pointer type mismatches are handled elsewhere or assumed compatible if this function is reached.
            return

        # Relaxation for cases like: T* ptr = &array_of_T;
        # Example: char* c = &x; (where x is char[2])
        # declared_type: char* (base_decl="char", pl_decl=1)
        # expr_type: char[2]* (base_expr_orig="char[2]", pl_expr=1) which represents char (*)[2]
        if pl_decl > 0 and pl_expr == pl_decl:  # Both are pointers of the same level
            # parse_array_type is assumed to be available from TransformHelperFunctions
            # It should take a type string like "char[2]" and return ("char", [dims])
            # or "char" and return ("char", [])
            ultimate_base_of_expr, dims_of_expr_base = parse_array_type(base_expr_orig)

            if dims_of_expr_base:  # True if base_expr_orig was an array type itself (e.g., "T[N]")
                if ultimate_base_of_expr == base_decl:
                    # This means declared type is T* and expression type is (Array of T)*.
                    # e.g., declared_type = "char*", expr_type = "char[2]*"
                    # base_decl = "char"
                    # base_expr_orig = "char[2]", from which ultimate_base_of_expr="char"
                    # This allows char* = &(char_array_variable);
                    print(f"[ Info ] line {line}, position {pos}: "
                          f"Allowing assignment of pointer-to-array '{expr_type}' to pointer '{declared_type}'. "
                          "This is a common C relaxation (e.g., char* p = &char_array_var; is often treated as p = char_array_var;).")
                    return  # Relaxed rule: allow assignment

        # Default checks if the above relaxation didn't apply
        if base_decl != base_expr_orig:
            print(f"[ Error ] line {line}, position {pos}: "
                  f"pointer base mismatch: '{declared_type}' vs '{expr_type}'")
            raise Exception("Pointer base mismatch")

        if pl_decl != pl_expr:
            # This check is important if bases are same but pointer levels differ,
            # e.g. char* vs char** or char vs char* (if pl_expr was 0 but pl_decl > 0)
            print(f"[ Error ] line {line}, position {pos}: "
                  f"pointer level mismatch: '{declared_type}' vs '{expr_type}'")
            raise Exception("Pointer level mismatch")

    def replace_with_constant(self, node):
        if isinstance(node, IdentifierNode):
            st = self.symbol_tables[self.current_function]
            var_name = node.value
            if var_name in st.symbols:
                var_type = st.symbols[var_name]
                # Bepaal of de variabele een pointer zelf is, en of deze pointer constant is
                # Of de variabele zelf is een gewone const (zonder pointer)

                base_type, pointer_level = self.split_base_and_pointerlevel(var_type)
                # Verwijder eventuele spaties om makkelijker te zoeken
                normalized_type = var_type.replace(" ", "")

                # Controleer of we te maken hebben met een pointervariabele
                if pointer_level > 0:
                    # Pointer.
                    # Als de pointer zelf constant is, staat ergens iets als `*const` in de declaratie,
                    # bijvoorbeeld "int*const" of "constint*const".
                    if "*const" in normalized_type:
                        # Dan is het een constant pointervariabele
                        const_val = st.get_constant(var_name)
                        if const_val is not None:
                            return LiteralNode(const_val)
                else:
                    # Gewone niet-pointer variabele
                    if var_type.strip().startswith("const"):
                        const_val = st.get_constant(var_name)
                        if const_val is not None:
                            return LiteralNode(const_val)
        return node

    def unify_scalar(self, node: TreeNode, target_type: str) -> TreeNode:
        """
        If node is already the target_type, do nothing.
        Otherwise cast node to that type, if possible.
        """
        node_type = self.infer_type(node)
        if not node_type:
            # fallback: cast
            return CastNode(TypeNode(target_type), node)
        if node_type == target_type:
            return node  # no change
        # if both in our type_ranks => cast
        if (node_type in self.type_ranks) and (target_type in self.type_ranks):
            return CastNode(TypeNode(target_type), node)
        # else error or fallback
        return CastNode(TypeNode(target_type), node)

    def visitArgumentList(self, ctx: GrammarParser.ArgumentListContext):
        """
        Leest de argumentList:
            expr (',' (expr | ID ('[' expr ']')*) )*
        en geeft een Python-list van AST-knooppunten terug.
        """
        if ctx is None:
            return []

        args = []
        children = ctx.getChildren()
        child_count = ctx.getChildCount()
        i = 0

        # 1) De grammar zegt dat het eerste onderdeel een expr is (bv. de format-string in printf).
        first_expr_ctx = ctx.expr(0)  # expr(0) bestaat volgens de grammar altijd
        first_node = self.visit(first_expr_ctx)
        args.append(first_node)
        i += 1

        # 2) Nu alle extra argumenten (expr of ID[...]...).
        expr_index = 1  # We hebben al expr(0) verwerkt, dus we beginnen met expr(1)

        while i < child_count:
            child = ctx.getChild(i)
            if child.getText() == ',':
                i += 1  # sla de komma over
                if i >= child_count:
                    break

                # Na een komma kijken we wat het volgende element is
                if expr_index < len(ctx.expr()):
                    # Als er nog een expr is, verwerk die
                    next_expr_ctx = ctx.expr(expr_index)
                    node = self.visit(next_expr_ctx)
                    args.append(node)
                    expr_index += 1
                    i += 1  # Ga naar het volgende element na de expr
                else:
                    # Anders moet het een van de andere typen zijn
                    next_child = ctx.getChild(i)

                    if isinstance(next_child, GrammarParser.AssignmentContext):
                        # Dit is een assignment (bijv. a = b)
                        node = self.visit(next_child)
                        args.append(node)
                        i += 1
                    elif isinstance(next_child, GrammarParser.ArrayAccessContext):
                        # Dit is een array access (bijv. a[0], a[0][0])
                        node = self.visit(next_child)
                        args.append(node)
                        i += 1
                    else:
                        # Voor andere mogelijke typen elementen
                        try:
                            node = self.visit(next_child)
                            args.append(node)
                        except Exception:
                            # Alleen vooruitgaan als we niet kunnen bezoeken
                            pass
                        i += 1
            else:
                i += 1  # Ga door naar het volgende element

        return args

    # ------------------------------------------------
    # If-elseIf-else Statements
    # ------------------------------------------------
    # Add these methods to the CSTtoASTTransformer class
    def visitIfStmt(self, ctx: GrammarParser.IfStmtContext):
        # 1. Evalueer de voorwaarde van 'if'
        condition_node = self.visit(ctx.condition())
        then_block = self.visit(ctx.thenBranch)

        # 3. Maak de IfNode
        if_node = IfNode(
            condition=condition_node,
            then_block=then_block,
            else_block=None,
            elif_nodes=[]
        )

        # 4. Verwerk alle else-if blokken
        #    (ctx.elseIfStatement() geeft waarschijnlijk een lijstje met 'else if'-delen)
        if ctx.elseIfStatement():
            for else_if_ctx in ctx.elseIfStatement():
                else_if_node = self.visitElseIfStmt(else_if_ctx)
                if_node.add_elif_block(else_if_node)

        # 5. Verwerk de else-branch (indien aanwezig)
        if ctx.elseStatement():
            else_block = self.visitElseStmt(ctx.elseStatement())
            if_node.else_block = else_block  # of else_block.else_block, afhankelijk van jouw AST-structuur

        return if_node

    def visitElseIfStmt(self, ctx: GrammarParser.ElseIfStmtContext):
        # Evalueer de voorwaarde voor de else-if branch
        condition_node = self.visit(ctx.condition())

        # Bouw de block voor de else-if-tak
        # then_block = BlockNode(isDifferentScope=True)
        # for stmt in ctx.thenBranch.statement():
        #     stmt_node = self.visit(stmt)
        #     then_block.add_statement(stmt_node)
        then_block = self.visit(ctx.thenBranch)

        # Maak een ElseIfNode en geef die terug
        else_if_node = ElseIfNode(condition_node, then_block)
        return else_if_node

    def visitElseStmt(self, ctx: GrammarParser.ElseStmtContext):
        # else_block = BlockNode(isDifferentScope=True)
        # for stmt in ctx.elseBranch.statement():
        #     stmt_node = self.visit(stmt)
        #     else_block.add_statement(stmt_node)
        else_block = self.visit(ctx.elseBranch)

        return ElseNode(None, else_block, None)

    def visitEnumDeclaration(self, ctx: GrammarParser.EnumDeclarationContext):
        enum_name = ctx.ID().getText()
        enum_values = {}

        # Start counting from 0
        current_value = 0

        for enum_value_ctx in ctx.enumList().enumValue():
            name = enum_value_ctx.ID().getText()

            # Detect explicit initializer with '='
            if enum_value_ctx.getChildCount() >= 3 and enum_value_ctx.getChild(1).getText() == '=':
                init_text = enum_value_ctx.getChild(2).getText()
                try:
                    current_value = int(init_text)
                except ValueError:
                    line, pos = enum_value_ctx.start.line, enum_value_ctx.start.column
                    raise Exception(
                        f"[Error] line {line}, pos {pos}: enum constant '{name}' requires an integer constant expression"
                    )

            # Assign the value and increment for the next constant
            enum_values[name] = current_value
            current_value += 1

        # Build and register
        enum_node = EnumNode(enum_name, enum_values)
        global_table = self.symbol_tables.setdefault("global", SymbolTable("global"))
        for const_name, const_val in enum_values.items():
            global_table.define_constant(const_name, const_val)
            self.enum_values[const_name] = const_val

        return enum_node

    def visitSwitch(self, ctx: GrammarParser.SwitchContext):
        # Visit the expression to switch on
        switch_expr = self.visit(ctx.expr())

        # Process all cases first to identify fallthrough
        case_nodes = []
        for case_ctx in ctx.switchCase():
            case_node = self.visit(case_ctx)
            case_nodes.append(case_node)

        # handle switch cases with break of fallthrough
        if_node = None
        i = 0

        while i < len(case_nodes):
            case_node = case_nodes[i]

            # Build the condition
            if isinstance(case_node, DefaultLabelNode):
                condition = None  # Default case
            else:
                condition = RelationalNode('==', switch_expr, case_node.expr)

            # Collect all statements, include from fallthrough cases
            all_statements = []
            current_idx = i
            has_break = False

            while current_idx < len(case_nodes):
                current_case = case_nodes[current_idx]
                for stmt in current_case.statements:

                    all_statements.append(stmt)

                    if contains_break(stmt):
                        has_break = True
                        break

                if has_break:
                    break  # stop outer while‑loop

                current_idx += 1

            # Create block with all collected statements
            then_block = BlockNode(False)
            for stmt in all_statements:
                then_block.add_statement(stmt)

            # Add to if-elif-else structure
            if condition is None:  # Default case
                if if_node:
                    if_node.add_else_block(then_block)
                else:
                    print(f"[ Error ] line {ctx.start.line}, position {ctx.start.column}: default case must be last")
                    raise Exception("Invalid default case position")

            elif if_node is None:  # First case
                if_node = IfNode(condition, then_block, None)
                if_node.transformed_from_switch()
            else:  # Subsequent cases
                elif_node = ElseIfNode(condition, then_block)
                if_node.add_elif_block(elif_node)

            # Move to the next unprocessed case
            i += 1

        return if_node

    def visitCaseLabel(self, ctx: GrammarParser.CaseLabelContext):
        case_expr = self.visit(ctx.constExpr())

        # Check if the expression is a constant
        if not self.is_constant_expression(case_expr):
            line = ctx.start.line
            pos = ctx.start.column
            print(f"[ Error ] line {line}, position {pos}: case expression must be a constant expression")
            raise Exception("Invalid case expression")

        statements = []
        for stmt_ctx in ctx.statement():
            stmt = self.visit(stmt_ctx)
            statements.append(stmt)

        if ctx.break_():
            statements.append(BreakNode())

        return CaseLabelNode(case_expr, statements)

    def visitDefaultLabel(self, ctx: GrammarParser.DefaultLabelContext):
        statements = []
        for stmt_ctx in ctx.statement():
            stmt = self.visit(stmt_ctx)
            statements.append(stmt)
        if ctx.break_():
            statements.append(BreakNode())

        return DefaultLabelNode(statements)

    def is_constant_expression(self, node):
        # letterlijke waarden zijn altijd constant
        if isinstance(node, LiteralNode):
            return True

        # identifiers: zoek naar een constante in de hele scope‑keten
        if isinstance(node, IdentifierNode):
            name = node.value

            # 1) enum‑waardes
            if name in self.enum_values:
                return True

            # 2) const‑macros / const‑variabelen, zoek opwaarts
            st = self.symbol_tables.get(self.current_function)
            while st is not None:
                if name in st.constants:
                    return True
                st = getattr(st, "parent", None)

        return False

    def visitConstExpr(self, ctx: GrammarParser.ConstExprContext):
        if ctx.ID():
            name = ctx.ID().getText()

            # — enum constant ->
            if name in self.enum_values:
                return LiteralNode(self.enum_values[name])

            # — #define of const ->
            value = self.lookup_constant(name)  # helper, zoekt in hele keten
            if value is not None:
                return LiteralNode(value)

            return IdentifierNode(name)  # fallback
        else:
            return self.visit(ctx.getChild(0))

    def visitBreak(self, ctx: GrammarParser.BreakContext):
        return BreakNode()

    def visitContinue(self, ctx: GrammarParser.ContinueContext):
        return ContinueNode()

    def visitFunctionDeclaration(self, ctx: GrammarParser.FunctionDeclarationContext):
        line = ctx.start.line
        pos = ctx.start.column
        current_file = self.current_file_path_stack[-1] if self.current_file_path_stack else "unknown file"

        return_type_node = self.visit(ctx.returnType())
        function_name = ctx.ID().getText()
        function_name_node = IdentifierNode(function_name)

        args = []
        if ctx.functionArgumentList() is not None:
            args = self.visitFunctionArgumentList(ctx.functionArgumentList())

        sig = self._fun_signature(return_type_node, args)
        entry = self.functions.get(function_name)

        if entry is None:
            self.functions[function_name] = {
                "signature": sig, "declared": True, "defined": False,
                "declarations": [{"file": current_file, "line": line, "pos": pos,
                                  "signature_str": self._sig_to_str(sig, function_name)}],
                "definition_loc": None
            }
        else:
            if entry["signature"] != sig:
                prev_decl_info = entry["declarations"][0]  # Neem de eerste als representatief
                raise Exception(f"[Error] File '{current_file}', line {line}, position {pos}: "
                                f"Conflicting types for function '{function_name}'.\n"
                                f"  Previous declaration: {prev_decl_info['signature_str']} (File '{prev_decl_info['file']}', line {prev_decl_info['line']})\n"
                                f"  Current declaration:  {self._sig_to_str(sig, function_name)}")
            entry["declared"] = True
            entry["declarations"].append(
                {"file": current_file, "line": line, "pos": pos, "signature_str": self._sig_to_str(sig, function_name)})

        return FunctionDeclarationNode(return_type_node, function_name_node, args)

    def visitFunctionArgumentList(self, ctx: GrammarParser.FunctionArgumentListContext):
        """
        Verwerkt alle parameters in een functionArgumentList,
        bv:   (const)? int x [][...], float y  ...
        en geeft een lijst van bijv. DeclarationNodes terug.
        """
        parameters = []
        if not ctx:
            return parameters

        # De grammar definieert dat er meerdere parameters kunnen staan, gescheiden door komma's.
        # We kunnen ze dus splitsen door te kijken naar subregels of kinderen.
        # Hier gebruiken we vaak ctx.getChildren() en filteren we komma’s weg.
        child_list = [c for c in ctx.getChildren() if c.getText() != ',']

        i = 0
        while i < len(child_list):
            maybe_const = None
            # Check of er 'const' staat
            if child_list[i].getText() == 'const':
                maybe_const = 'const'
                i += 1

            # Vervolgens het type (int, float, char, etc. eventueel met *)
            type_node = self.visit(child_list[i])  # Dit zou moeten resulteren in een TypeNode
            i += 1

            # Dan de naam van de parameter
            param_name = child_list[i].getText()
            param_id_node = IdentifierNode(param_name)
            i += 1

            # Check of er array-dimensies zijn: '[' expr? ']' mogelijk herhaald.
            # Zolang het volgende token '[' is, parsen we die.
            while i < len(child_list) and child_list[i].getText() == '[':
                i += 1  # sla '[' over
                # check expr of ']'?
                if child_list[i].getText() != ']':
                    # Het is een expr
                    dim_expr = self.visit(child_list[i])
                    i += 1
                    # Sluitende ']'
                    if child_list[i].getText() == ']':
                        i += 1
                    # Voeg deze dimensie toe aan de type-beschrijving
                    # bijv. type_node.value += f"[{dim_expr.value}]"
                    # Of maak er later in je AST-structuur iets voor
                    type_node.value += f"[{dim_expr.value}]"
                else:
                    # Direct ']' => ongespecificeerde arraydim
                    i += 1
                    type_node.value += "[]"

            # Bouw een DeclarationNode om de parameter in de AST te representeren
            param_decl_node = DeclarationNode(type_node, param_id_node)

            # Als 'const' van toepassing is, voeg dat toe aan de type-string
            if maybe_const:
                param_decl_node.type.value = "const " + param_decl_node.type.value

            parameters.append(param_decl_node)

        return parameters

    # --------------------------------------------------------------------
    #  visitFunctionDefinition  – eerst pre-declareren, dan body parsen
    # --------------------------------------------------------------------
    def visitFunctionDefinition(self, ctx: GrammarParser.FunctionDefinitionContext):
        line, pos = ctx.start.line, ctx.start.column
        if self.current_file_path_stack:
            current_file = self.current_file_path_stack[-1]
        else: current_file = "unknown file"

        return_type_node = self.visit(ctx.returnType())
        function_name = ctx.ID().getText()
        function_name_nd = IdentifierNode(function_name)

        args = []
        if ctx.functionArgumentList():
            args = self.visitFunctionArgumentList(ctx.functionArgumentList())

        sig = self._fun_signature(return_type_node, args)
        entry = self.functions.get(function_name)

        if entry is None:
            self.functions[function_name] = {
                "signature": sig, "declared": True, "defined": True,
                "declarations": [{"file": current_file, "line": line, "pos": pos,
                                  "signature_str": self._sig_to_str(sig, function_name)}],
                "definition_loc": {"file": current_file, "line": line, "pos": pos}
            }
        else:
            if entry["signature"] != sig:
                prev_decl_info = entry["declarations"][0]
                raise Exception(f"[Error] File '{current_file}', line {line}, position {pos}: "
                                f"Conflicting types for function '{function_name}' (in definition).\n"
                                f"  Previous declaration: {prev_decl_info['signature_str']} (File '{prev_decl_info['file']}', line {prev_decl_info['line']})\n"
                                f"  Current definition:  {self._sig_to_str(sig, function_name)}")
            if entry["defined"]:
                prev_def_info = entry["definition_loc"]
                raise Exception(f"[Error] File '{current_file}', line {line}, position {pos}: "
                                f"Redefinition of function '{function_name}'.\n"
                                f"  Previous definition was at File '{prev_def_info['file']}', line {prev_def_info['line']}, position {prev_def_info['pos']}.")
            entry["defined"] = True
            entry["definition_loc"] = {"file": current_file, "line": line, "pos": pos}
            # Een definitie is ook een declaratie
            entry["declarations"].append(
                {"file": current_file, "line": line, "pos": pos, "signature_str": self._sig_to_str(sig, function_name)})

        # Symbol table voor functie-scope (parameters, lokale vars)
        if function_name not in self.symbol_tables or self.symbol_tables[
            function_name].function_name != function_name:  # Voorkom overschrijven als ST al bestaat en correct is
            self.symbol_tables[function_name] = SymbolTable(function_name)
            self.symbol_tables[function_name].parent = self.symbol_tables.get("global")

        old_current_scope_name = self.current_function
        self.current_function = function_name

        for p_decl_node in args:
            param_line = p_decl_node.identifier.line if hasattr(p_decl_node.identifier, 'line') else line
            param_pos = p_decl_node.identifier.pos if hasattr(p_decl_node.identifier, 'pos') else pos
            try:
                self.symbol_tables[function_name].define_symbol(
                    p_decl_node.identifier.value, p_decl_node.type.value,
                    param_line, param_pos
                )
            except Exception as e:  # Herdefinitie van parameter
                raise Exception(f"File '{current_file}', line {param_line}, pos {param_pos}: {e}")

        body_block = self.visit(ctx.block())  # Roep visit aan op de block context

        self.current_function = old_current_scope_name

        return FunctionDefinitionNode(
            return_type_node, function_name_nd, args, body_block,
        )

    def visitCustomFunction(self, ctx: GrammarParser.CustomFunctionContext):
        line, pos = ctx.start.line, ctx.start.column
        fname = ctx.ID().getText()
        fname_node = IdentifierNode(fname)

        args: List[TreeNode] = []
        for arg_list_ctx in ctx.argumentList():
            args.extend(self.visitArgumentList(arg_list_ctx))

        # <<< NIEUW >>>
        args = self._check_function_call(fname, args, line, pos)

        return FunctionCallNode(fname_node, args)

    def visitStructDeclaration(self, ctx: GrammarParser.StructDeclarationContext):
        struct_name = ctx.ID().getText()
        struct_fields = []

        # Process all fields
        structMemberList = ctx.structMemberList()
        for field_ctx in structMemberList.children:
            node = self.visit(field_ctx)
            struct_fields.append(node)

        struct_node = StructNode(struct_name, struct_fields)

        # Store the struct in the symbol table
        self.structs[struct_name] = struct_node
        self.struct_nodes.append(struct_node)

        return struct_node

    def visitStructMember(self, ctx: GrammarParser.StructMemberContext):
        # Get the type and identifier
        type_node = self.visit(ctx.structMemberType().type_())
        id_node = IdentifierNode(ctx.ID().getText())

        # Check for array dimensions
        array_dimensions = []
        for i in range(1, ctx.getChildCount()):
            if ctx.getChild(i).getText() == '[':
                expr_node = self.visit(ctx.getChild(i + 1))
                array_dimensions.append(expr_node)

        if array_dimensions:
            # Build the dimension string
            dim_str = "".join("[" + (str(dim.value) if dim else "") + "]" for dim in array_dimensions)
            type_node.value += dim_str

        # Construct the struct member node
        struct_member_node = StructMemberNode(type_node, id_node)

        return struct_member_node

    def visitStructAndUnionFieldAssignment(self, ctx: GrammarParser.StructAndUnionFieldAssignmentContext):
        # Get the identifier (struct/union)
        struct_id_node = IdentifierNode(ctx.getChild(0).getText())

        # Check if the identifier is defined
        self.check_identifier_defined(struct_id_node, ctx.start.line, ctx.start.column)

        # Get the field identifier
        field_id_node = IdentifierNode(ctx.getChild(2).getText())

        struct_field_access = None

        # Check if the field is an array
        field_name = ctx.getChild(2).getText()
        struct_name = self.get_symbol_type_for_id(struct_id_node.value)

        # Handle struct and union differently
        if struct_name in self.structs:
            # Handle struct case
            struct_node = self.structs[struct_name]
            for member in struct_node.members:
                if member.identifier_node.value == field_name:
                    # Check if field is an array
                    if '[' in member.type_node.value:  # Handle array access
                        array_indices = []
                        i = 3  # Start checking for array indices after the field name
                        while i < ctx.getChildCount() and ctx.getChild(i).getText() == '[':
                            if ctx.getChild(i + 1).getText() != ']':
                                index_expr = self.visit(ctx.getChild(i + 1))
                                array_indices.append(index_expr)
                            i += 3  # Skip over '[', expr, and ']'

                        # Create array access node
                        array_access = ArrayAccessNode(field_id_node, array_indices)
                        struct_field_access = StructAndUnionFieldAccessNode(struct_id_node, array_access, struct_node)
                        break
                    else:
                        struct_field_access = StructAndUnionFieldAccessNode(struct_id_node, field_id_node, struct_node)
                        break
        else:
            # Handle union case
            struct_node = self.unions.get(struct_name)
            if struct_node:
                for member in struct_node.members:
                    if member.identifier_node.value == field_name:
                        # Handle array inside union
                        if '[' in member.type_node.value:  # Handle array access in union
                            array_indices = []
                            i = 3  # Start checking for array indices after the field name
                            while i < ctx.getChildCount() and ctx.getChild(i).getText() == '[':
                                if ctx.getChild(i + 1).getText() != ']':
                                    index_expr = self.visit(ctx.getChild(i + 1))
                                    array_indices.append(index_expr)
                                i += 3  # Skip over '[', expr, and ']'

                            # Create array access node
                            array_access = ArrayAccessNode(field_id_node, array_indices)
                            struct_field_access = StructAndUnionFieldAccessNode(struct_id_node, array_access,
                                                                                struct_node)
                            break
                        else:
                            struct_field_access = StructAndUnionFieldAccessNode(struct_id_node, field_id_node,
                                                                                struct_node)
                            break
            else:
                print(
                    f"[ Error ] line {ctx.start.line}, position {ctx.start.column}: Union '{struct_name}' is not defined.")
                raise Exception("Undefined union")

        # Get the expression to assign to the field
        expr_list = ctx.expr()
        expr_node = self.visit(expr_list[-1])  # Always take the last expression in case of multiple terms

        if struct_field_access is None:
            struct_field_access = StructAndUnionFieldAccessNode(struct_id_node, field_id_node, struct_node)

        # Create the assignment node
        assignment_node = StructAndUnionFieldAssignmentNode(
            struct_id_node,
            struct_field_access.field_id_node,
            expr_node,
            struct_node
        )

        return assignment_node

    def visitStructAndUnionPointerAssignment(self, ctx: GrammarParser.StructAndUnionPointerAssignmentContext):
        # Get the identifier (struct/union)
        struct_id_node = IdentifierNode(ctx.getChild(0).getText())

        # Check if the identifier is defined
        self.check_identifier_defined(struct_id_node, ctx.start.line, ctx.start.column)

        # Get the field identifier
        field_id_node = IdentifierNode(ctx.getChild(2).getText())

        struct_pointer_access = None

        # Check if the field is an array
        field_name = ctx.getChild(2).getText()
        struct_name = self.get_symbol_type_for_id(struct_id_node.value)
        struct_name = struct_name.replace("*", "")
        struct_definition_node = self.structs[struct_name]
        if struct_name in self.structs:
            # Handle struct case
            for member in struct_definition_node.members:
                if member.identifier_node.value == field_name:
                    if '[' in member.type_node.value:  # Handle array access
                        array_indices = []
                        i = 3  # Start checking for array indices after the field name
                        while i < ctx.getChildCount() and ctx.getChild(i).getText() == '[':
                            if ctx.getChild(i + 1).getText() != ']':
                                index_expr = self.visit(ctx.getChild(i + 1))
                                array_indices.append(index_expr)
                            i += 3  # Skip over '[', expr, and ']'

                        # Create array access node
                        array_access = ArrayAccessNode(field_id_node, array_indices)
                        struct_pointer_access = StructAndUnionPointerAccessNode(struct_id_node, array_access,
                                                                                struct_definition_node)
                        break
        else:
            # Handle union case
            struct_node = self.unions.get(struct_name)
            if struct_node:
                for member in struct_node.members:
                    if member.identifier_node.value == field_name:
                        if '[' in member.type_node.value:  # Handle array access in union
                            array_indices = []
                            i = 3  # Start checking for array indices after the field name
                            while i < ctx.getChildCount() and ctx.getChild(i).getText() == '[':
                                if ctx.getChild(i + 1).getText() != ']':
                                    index_expr = self.visit(ctx.getChild(i + 1))
                                    array_indices.append(index_expr)
                                i += 3  # Skip over '[', expr, and ']'

                            # Create array access node
                            array_access = ArrayAccessNode(field_id_node, array_indices)
                            struct_pointer_access = StructAndUnionPointerAccessNode(struct_id_node, array_access,
                                                                                    struct_definition_node)
                            break
                        else:
                            struct_pointer_access = StructAndUnionPointerAccessNode(struct_id_node, field_id_node,
                                                                                    struct_definition_node)
                            break
            else:
                print(
                    f"[ Error ] line {ctx.start.line}, position {ctx.start.column}: Union '{struct_name}' is not defined.")
                raise Exception("Undefined union")

        # Get the expression to assign to the field
        if struct_pointer_access is None:
            expr_list = ctx.expr()
            expr_node = self.visit(expr_list[0])
            struct_pointer_access = StructAndUnionPointerAccessNode(struct_id_node, field_id_node,
                                                            struct_definition_node)
        else:
            expr_list = ctx.expr()
            expr_node = self.visit(expr_list[-1])

        # Create the assignment node
        assignment_node = StructAndUnionPointerAssignmentNode(struct_id_node, struct_pointer_access.field_id_node,
                                                              expr_node, struct_definition_node)

        return assignment_node

    def visitStructAndUnionFieldAccess(self, ctx: GrammarParser.StructAndUnionFieldAccessContext):
        struct_id_node = IdentifierNode(ctx.getChild(0).getText())

        self.check_identifier_defined(struct_id_node, ctx.start.line, ctx.start.column)

        field_id_node = IdentifierNode(ctx.getChild(2).getText())

        struct_name = self.get_symbol_type_for_id(struct_id_node.value)
        struct_name = struct_name.replace("struct", "").replace("union", "")  # Remove struct/union

        # Handle union/struct differently
        if struct_name in self.structs:
            struct_definition_node = self.structs[struct_name]
        elif struct_name in self.unions:
            struct_definition_node = self.unions[struct_name]
        else:
            print(f"[ Error ] line {ctx.start.line}, position {ctx.start.column}: '{struct_name}' is not defined.")
            raise Exception("Undefined struct or union")

        # Create the access node for union or struct
        access_node = StructAndUnionFieldAccessNode(struct_id_node, field_id_node, struct_definition_node)

        return access_node

    def visitStructAndUnionPointerAccess(self, ctx: GrammarParser.StructAndUnionPointerAccessContext):
        # Get the identifier (struct/union)
        struct_id_node = IdentifierNode(ctx.getChild(0).getText())

        # Check if the identifier is defined
        self.check_identifier_defined(struct_id_node, ctx.start.line, ctx.start.column)

        # Get the field identifier
        field_id_node = IdentifierNode(ctx.getChild(2).getText())

        # Retrieve the struct or union definition
        struct_name = self.get_symbol_type_for_id(struct_id_node.value)

        struct_name = struct_name.replace("struct", "").replace("union", "")  # Remove "struct" or "union"
        struct_name = struct_name.replace("*", "")  # Remove pointer indication

        # Check if it's defined in either structs or unions
        if struct_name not in self.structs and struct_name not in self.unions:
            print(f"[ Error ] line {ctx.start.line}, position {ctx.start.column}: '{struct_name}' is not defined")
            raise Exception("Undefined struct or union")

        # Determine which definition to use: struct or union
        if struct_name in self.structs:
            struct_definition_node = self.structs[struct_name]
        else:
            struct_definition_node = self.unions[struct_name]

        # Create the access node for pointer access
        access_node = StructAndUnionPointerAccessNode(struct_id_node, field_id_node, struct_definition_node)

        return access_node

    def visitUnionDeclaration(self, ctx: GrammarParser.UnionDeclarationContext):
        union_name = ctx.ID().getText()
        union_fields = []

        unionMemberList = ctx.unionMemberList()
        for field_ctx in unionMemberList.children:
            node = self.visit(field_ctx)
            union_fields.append(node)

        union_node = UnionNode(union_name, union_fields)

        self.unions[union_name] = union_node
        self.union_nodes.append(union_node)

        return union_node


    def visitUnionMember(self, ctx: GrammarParser.UnionMemberContext):
        type_node = self.visit(ctx.unionMemberType().type_())
        id_node = IdentifierNode(ctx.ID().getText())

        # Optional: check for arrays
        array_dimensions = []
        for i in range(1, ctx.getChildCount()):
            if ctx.getChild(i).getText() == '[':
                expr_node = self.visit(ctx.getChild(i + 1))
                array_dimensions.append(expr_node)

        if array_dimensions:
            # Build the dimension string
            dim_str = "".join("[" + (str(dim.value) if dim else "") + "]" for dim in array_dimensions)
            type_node.value += dim_str

        union_member_node = UnionMemberNode(type_node, id_node)
        return union_member_node


    def _find_file(self, header_name: str, is_system_include: bool) -> str | None:
        search_paths = []
        if not is_system_include and self.current_file_path_stack:
            current_dir = os.path.dirname(self.current_file_path_stack[-1])
            search_paths.append(current_dir)

        search_paths.extend(self.include_paths)

        for path_dir in search_paths:
            full_path = os.path.abspath(os.path.join(path_dir, header_name))
            if os.path.exists(full_path):
                return full_path
        return None

    def _parse_included_file_content(self, file_path: str):
        try:
            self.current_file_path_stack.append(file_path)

            input_stream = FileStream(file_path, encoding='utf-8')
            lexer = GrammarLexer(input_stream)
            stream = CommonTokenStream(lexer)
            parser = GrammarParser(stream)
            tree = parser.start()

            self.visit(tree)

        except FileNotFoundError:
            includer = self.current_file_path_stack[-2] if len(self.current_file_path_stack) > 1 else "source file"
            print(f"[Warning] In '{includer}': Header file not found: {file_path}")
        except Exception as e:
            includer = self.current_file_path_stack[-2] if len(self.current_file_path_stack) > 1 else "source file"
            print(f"[Warning] In '{includer}': Failed to parse header file {file_path}: {e}")
        finally:
            if self.current_file_path_stack:
                self.current_file_path_stack.pop()


    def _sig_to_str(self, sig, func_name):
        ret_type, params = sig
        param_str = ", ".join(params) if params else "void"
        return f"{ret_type} {func_name}({param_str})"

    def visitTypedefDeclaration(self, ctx:GrammarParser.TypedefDeclarationContext):
        """
        Verwerkt typedef declaraties.
        """
        # make new ctx for typedef
        child_count = ctx.getChildCount()
        # self.visitType(new_ctx)

        typedef_name = ctx.ID().getText()
        # Check if the typedef name is already defined
        if typedef_name in self.symbol_tables[self.current_function].symbols or typedef_name in ('int', 'float', 'char'):
            raise Exception(f"[Error] line {ctx.start.line}, pos {ctx.start.column}: Typedef '{typedef_name}' is already defined.")

        identifier_node = IdentifierNode(typedef_name)

        type_node = self.visit(ctx.type_())

        # Voeg de typedef toe aan de symbol table
        self.symbol_tables[self.current_function].define_symbol(typedef_name, type_node.value, ctx.start.line, ctx.start.column)

        typedefNode = TypedefNode(type_node, identifier_node)

        # if ctx.const():
        #     typedefNode.

        return typedefNode