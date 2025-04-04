import os


class SymbolTableVisitor:
    def __init__(self, symbol_tables):
        self.nodeCounter = 0
        self.symbol_tables = symbol_tables

    def SymbolTableToDot(self, filename):
        """
        Convert a symbol table to a DOT visualization.

        Args:
            filename: Output filename for the DOT file
        """
        # Create the output directory if it doesn't exist
        os.makedirs("output_files/dot_files", exist_ok=True)

        file_path = f"output_files/dot_files/{filename}"

        with open(file_path, 'w') as f:
            f.write("digraph SymbolTable {\n")
            f.write('node [shape=record];\n')

            f.write(f'global_scope [label="Global", style=filled, fillcolor=lightgray];\n')

            # Process each symbol table based on its hierarchy
            for symbol_table_name, symbol_table in self.symbol_tables.items():
                if symbol_table.parent is None:
                    # This is a top-level symbol table, connect it to the global scope
                    table_id = f"table_{symbol_table_name}"
                    f.write(f'{table_id} [label="{symbol_table_name}", style=filled, fillcolor=lightblue];\n')
                    f.write(f'global_scope -> {table_id};\n')

                    # Process the symbols in this table
                    for name, info in symbol_table.symbols.items():
                        self._add_symbol_node(name, info, table_id, f)

                    # Process child scopes if they exist
                    if hasattr(symbol_table, 'children'):
                        for i, child_scope in enumerate(symbol_table.children):
                            child_id = f"scope{self.nodeCounter}"
                            self.nodeCounter += 1

                            f.write(
                                f'{child_id} [label="{child_scope.function_name}", style=filled, fillcolor=lightblue];\n')
                            f.write(f'{table_id} -> {child_id};\n')

                            # Process the child scope recursively
                            self._process_child_scope(child_scope, child_id, f)

            f.write("}\n")

    def _process_child_scope(self, scope, parent_id, f):
        """Process a child scope and its symbols recursively"""
        # Process symbols in this scope
        if hasattr(scope, 'symbols') and scope.symbols:
            for name, info in scope.symbols.items():
                self._add_symbol_node(name, info, parent_id, f)

        # Process nested scopes if they exist
        if hasattr(scope, 'children'):
            for i, child_scope in enumerate(scope.children):
                child_id = f"scope{self.nodeCounter}"
                self.nodeCounter += 1

                f.write(f'{child_id} [label="{child_scope.function_name}", style=filled, fillcolor=lightblue];\n')
                f.write(f'{parent_id} -> {child_id};\n')

                # Recursive call for each child
                self._process_child_scope(child_scope, child_id, f)

    def _add_symbol_node(self, name, info, parent_id, f):
        """Add a node for a single symbol"""
        node_id = f"node{self.nodeCounter}"
        self.nodeCounter += 1

        # Extract symbol information
        label_parts = [name]

        # Get type information
        symbol_type = info
        label_parts.append(f"Type: {symbol_type}")

        # Check if constant
        is_const = False
        if 'const' in info:
            label_parts.append("Const: True")

        # Add other attributes
        if isinstance(info, dict):
            for k, v in info.items():
                if k not in ('name', 'type', 'const') and v is not None:
                    label_parts.append(f"{k}: {v}")
        elif hasattr(info, '__dict__'):
            for k, v in vars(info).items():
                if k not in ('name', 'type', 'const') and v is not None:
                    label_parts.append(f"{k}: {v}")

        # Join all parts with a separator
        label = " | ".join(str(part) for part in label_parts)

        # Choose a color based on the symbol type
        fillcolor = "white"
        if is_const:
            fillcolor = "lightgreen"
        elif '*' in str(symbol_type):  # Pointer type
            fillcolor = "lightyellow"
        elif 'function' in str(symbol_type).lower():
            fillcolor = "lightpink"
        elif 'array' in str(symbol_type).lower():
            fillcolor = "lightblue"

        f.write(f'{node_id} [label="{{{label}}}", style=filled, fillcolor={fillcolor}];\n')
        f.write(f'{parent_id} -> {node_id};\n')
