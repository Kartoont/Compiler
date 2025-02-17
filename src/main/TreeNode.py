from src import *
from typing import Any, List, Optional, Type, TypeVar

T = TypeVar("T", bound="TreeNode")


class TreeNode:
    def __init__(self, line_number: str = "unknown") -> None:
        self.parent_node: Optional["TreeNode"] = None
        self.child_nodes: List["TreeNode"] = []
        self.line_number: str = line_number

        self.node_type: Optional[Type] = None  # The type this node is/returns.
        self.normal_termination: bool = True
        self.is_reachable: bool = False

    def get_value(self) -> Any:
        return None

    def set_value(self, value: Any) -> None:
        pass

    def append_child(self, child: "TreeNode") -> "TreeNode":
        child.parent_node = self
        self.child_nodes.append(child)
        return child

    def replace_self(self, replacement: "TreeNode") -> None:
        for child in self.child_nodes:
            replacement.append_child(child)
        replacement.line_number = self.line_number
        if self.parent_node:
            self.parent_node.swap_child(self, replacement)

    def get_parent(self) -> Optional["TreeNode"]:
        return self.parent_node

    def get_child_at_index(self, index: int) -> "TreeNode":
        return self.child_nodes[index]

    def child_count(self) -> int:
        return len(self.child_nodes)

    def next_sibling(self) -> Optional["TreeNode"]:
        if not self.parent_node:
            return None
        siblings = self.parent_node.child_nodes
        index = siblings.index(self) + 1
        return siblings[index] if index < len(siblings) else None

    def previous_sibling(self) -> Optional["TreeNode"]:
        if not self.parent_node:
            return None
        siblings = self.parent_node.child_nodes
        index = siblings.index(self) - 1
        return siblings[index] if index >= 0 else None

    def swap_child(self, old_child: "TreeNode", new_child: "TreeNode") -> "TreeNode":
        try:
            idx = self.child_nodes.index(old_child)
        except ValueError:
            raise ValueError("The old child is not a child of this node.")
        self.child_nodes[idx] = new_child
        new_child.parent_node = self
        return new_child

    def insert_child_at(self, pos: int, child: "TreeNode") -> None:
        self.child_nodes.insert(pos, child)
        child.parent_node = self

    def remove_child(self, child: "TreeNode") -> None:
        self.child_nodes.remove(child)

    def remove_child_at(self, pos: int) -> None:
        del self.child_nodes[pos]

    def is_leaf_node(self) -> bool:
        return not self.child_nodes

    def is_root_node(self) -> bool:
        return self.parent_node is None

    def is_first_child(self) -> bool:
        return self.parent_node is not None and self.parent_node.child_nodes[0] is self

    def find_first_instance(self, search_type: Type[T]) -> Optional[T]:
        if isinstance(self, search_type):
            return self  # type: ignore
        if self.parent_node:
            return self.parent_node.find_first_instance(search_type)
        return None

    def label(self) -> str:
        return "Root"

    def get_node_type(self) -> Optional[Type]:
        return self.node_type

    def set_node_type(self, typ: Type) -> None:
        self.node_type = typ