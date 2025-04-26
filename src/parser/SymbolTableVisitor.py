import os

class SymbolTableVisitor:
    def __init__(self, symbol_tables):
        self.nodeCounter = 0
        self.symbol_tables = symbol_tables

    def SymbolTableToDot(self, filename):
        """
        Convert a set of symbol tables into a single DOT file,
        drawing arrows from parent tables (or global_scope) to each table,
        and from each table to its symbols.
        """
        os.makedirs("output_files/dot_files", exist_ok=True)
        fout = f"output_files/dot_files/{filename}"

        # 1) Precompute één ID per tabel
        table_ids = {
            name: f"table_{name}"
            for name in self.symbol_tables
        }

        with open(fout, 'w') as f:
            f.write("digraph SymbolTable {\n")
            f.write("  node [shape=record];\n")

            # 2) Maak alle tabel‐nodes
            for name in table_ids:
                f.write(f'  {table_ids[name]} [label="{name}", style=filled, fillcolor=lightblue];\n')
            f.write("\n")

            # 3) Teken parent‐child relaties
            for name, table in self.symbol_tables.items():
                src = table_ids[name]
                if getattr(table, "parent", None) is None:
                    # geen parent → verbind met globale symbol tabel node
                    global_id = table_ids.get("global")
                    # if global_id:
                    #     f.write(f'  {global_id} -> {src};\n')
                else:
                    # parent bestaat → verbind met parent‐tabel
                    parent_name = table.parent.function_name \
                                  if hasattr(table.parent, "function_name") \
                                  else table.parent
                    dst = table_ids.get(parent_name)
                    if dst:
                        f.write(f'  {dst} -> {src};\n')
            f.write("\n")

            # 4) Voeg per tabel alle symbolen toe
            for name, table in self.symbol_tables.items():
                parent_id = table_ids[name]
                for sym_name, sym_info in table.symbols.items():
                    self._add_symbol_node(sym_name, sym_info, parent_id, f)

            f.write("}\n")

    def _add_symbol_node(self, name, info, parent_id, f):
        """Voeg één symbool‐node toe onder parent_id"""
        nid = f"node{self.nodeCounter}"
        self.nodeCounter += 1

        parts = [name]
        fill = "white"

        # Functie detectie
        if isinstance(info, dict) and "return_type" in info:
            parts.append(f"Return: {info['return_type']}")
            params = info.get("parameters", [])
            if params:
                pstr = ", ".join(f"{n}: {t}" for n, t in params)
                parts.append(f"Params: {pstr}")
            fill = "lightpink"
        else:
            # normaal symbool
            # haal type uit dict of neem geheel info
            if isinstance(info, dict):
                typ = info.get("type", str(info))
            else:
                typ = info
            parts.append(f"Type: {typ}")

            # const?
            if isinstance(info, dict) and info.get("const", False):
                parts.append("Const: True")
                fill = "lightgreen"

            # andere velden in dict of object
            if isinstance(info, dict):
                for k, v in info.items():
                    if k not in ("type", "const") and v is not None:
                        parts.append(f"{k}: {v}")
            elif hasattr(info, "__dict__"):
                for k, v in vars(info).items():
                    if k not in ("type", "const") and v is not None:
                        parts.append(f"{k}: {v}")

            # kleur op basis van type‐string
            tstr = str(typ).lower()
            if "*" in tstr:
                fill = "lightyellow"
            elif "array" in tstr:
                fill = "lightblue"

        label = " | ".join(parts)
        f.write(f'  {nid} [label="{{{label}}}", style=filled, fillcolor={fill}];\n')
        f.write(f'  {parent_id} -> {nid};\n')