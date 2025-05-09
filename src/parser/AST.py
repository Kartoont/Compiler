from src.parser.TreeNode import *
from pathlib import Path
import os


class AST:
    def __init__(self, root: Optional[TreeNode] = None) -> None:
        self.root: TreeNode = root if root is not None else TreeNode("root")

    def accept_visitor(self, visitor: Any) -> None:
        self._traverse(self.root, visitor)

    def _traverse(self, node: TreeNode, visitor: Any) -> None:
        visitor.enter_node(node)
        for child in node.child_nodes:
            self._traverse(child, visitor)
        visitor.exit_node(node)

    def print_tree(self) -> None:
        self._print_node(self.root, 0)

    def _print_node(self, node: TreeNode, depth: int) -> None:
        indent = "  " * depth
        print(f"{indent}{node.value}")
        for child in node.child_nodes:
            self._print_node(child, depth + 1)


class ASTVisitor:
    def __init__(self, ast: AST) -> None:
        self.ast = ast
        self.AstFile = None
        self.SymbFile = None
        self.nodeCounter = 0

    def ASTtoDot(self, filename: str) -> None:
        target = Path(filename)

        target.parent.mkdir(parents=True, exist_ok=True)

        self.AstFile = str(target)

        # Schrijf het .dot‑bestand
        with open(self.AstFile, "w", encoding="utf-8") as f:
            f.write("digraph G {\n")
            f.write('"root" [label="Program"];\n')
            for node in self.ast.root.child_nodes:
                current = self._traverse(node, f)
                f.write(f'"root" -> "{current}";\n')
            f.write("}\n")


    def _traverse(self, node: TreeNode, f) -> str:
        current_node_id = f"node{self.nodeCounter}"
        self.nodeCounter += 1

        # write current node
        if type(node) is ConstNode:
            f.write(f'"{current_node_id}" [label="{node.value}", style="filled"];\n')
        elif type(node) is CommentNode:
            f.write(f'"{current_node_id}" [label="{node.__str__()}", style="filled", fillcolor="lightblue"];\n')
        else:
            f.write(f'"{current_node_id}" [label="{node.value}"];\n')

        # write children
        for child in node.child_nodes:
            child_node_id = self._traverse(child, f)
            f.write(f'"{current_node_id}" -> "{child_node_id}";\n')

        return current_node_id






