class SymbolTableVisitor:
    """
    Traverses the in‑memory symbol‑table structure that the CST/AST‑transformer
    builds and writes a Graphviz DOT file representing every scope and the
    parent‑child relations between them.
    """

    def __init__(self, symbol_tables: dict[str, "SymbolTable"]):
        # symbol_tables = {"global": SymbolTable(...), "main": …, …}
        self.symbol_tables = symbol_tables


    def SymbolTableToDot(self, output_path: str) -> None:
        """
        Write the symbol‑table hierarchy to *output_path* in Graphviz DOT
        format.  Each scope becomes a box‑shaped node whose label lists all
        identifiers defined in that scope.  Parent pointers create directed
        edges so that `global -> main` and so on.
        """
        with open(output_path, "w", encoding="utf-8") as dot:
            dot.write("digraph SymbolTables {\n")
            dot.write("    node [shape=box, fontname=\"monospace\"];\n\n")

            for scope_name, table in self.symbol_tables.items():
                # Scope node
                dot.write(
                    f'    "{scope_name}" '
                    f'[label="{scope_name}", style=filled, fillcolor="#b7dcef"];\n'
                )

                # Variable / symbol nodes
                for ident, typ in table.symbols.items():
                    if ident == "return":
                        continue  # niet als aparte node, alleen voor type‑checking
                    var_node = f"{scope_name}.{ident}"
                    label = f"{ident}\\nType: {typ}"
                    dot.write(f'    "{var_node}" [label="{label}"];\n')
                    dot.write(f'    "{scope_name}" -> "{var_node}";\n')

            dot.write("\n")
            id_to_scope: dict[int, str] = {
                id(tbl): scope for scope, tbl in self.symbol_tables.items()
            }

            for scope_name, table in self.symbol_tables.items():
                if table.parent is None:
                    continue
                parent_scope = id_to_scope.get(id(table.parent))
                if parent_scope is not None:
                    dot.write(f'    "{parent_scope}" -> "{scope_name}";\n')
            dot.write("}\n")