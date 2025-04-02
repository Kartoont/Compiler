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

            # Create the symbol table root node
            f.write('symboltable [label="Symbol Table", style=filled, fillcolor=lightgray];\n')

            # Process the symbol table based on its structure
            self._process_symbol_table(self.symbol_tables.get('main'), "symboltable", f)

            f.write("}\n")

    def _process_symbol_table(self, scope, parent_id, f):
        """Process a scope in the symbol table"""
        f.write(f'{parent_id} [label="{scope.function_name}", style=filled, fillcolor=lightblue];\n')

        # Find the symbols collection
        symbols = None
        if hasattr(scope, 'symbols'):
            symbols = scope.symbols
        elif hasattr(scope, 'table'):
            symbols = scope.table
        elif isinstance(scope, dict):
            symbols = scope

        # Process symbols if found
        if symbols:
            try:
                for name, info in symbols.items():
                    self._add_symbol_node(name, info, parent_id, f)
            except (TypeError, AttributeError) as e:
                f.write(f'error_{self.nodeCounter} [label="Error: {e}", color=red];\n')
                f.write(f'{parent_id} -> error_{self.nodeCounter};\n')
                self.nodeCounter += 1

        # Process nested scopes if they exist
        if hasattr(scope, 'children'):
            for i, child_scope in enumerate(scope.children):
                scope_id = f"scope{self.nodeCounter}"
                self.nodeCounter += 1

                f.write(f'{scope_id} [label="Scope {i}", style=filled, fillcolor=lightblue];\n')
                f.write(f'{parent_id} -> {scope_id};\n')

                self._process_symbol_table(child_scope, scope_id, f)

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
