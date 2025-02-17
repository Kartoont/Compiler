from typing import Optional, Any
from src.main.TreeNode import *  # Ensure that TreeNode is available from your src module.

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
        print(f"{indent}{node.label()}")
        for child in node.child_nodes:
            self._print_node(child, depth + 1)