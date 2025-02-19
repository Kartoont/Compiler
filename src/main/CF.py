from src.main.TreeNode import *
from src.main.AST import AST

class ConstantFoldingVisitor:
    def __init__(self, enable_constant_folding=True):
        self.enable_constant_folding = enable_constant_folding

    def enter_node(self, node: TreeNode) -> None:
        if not self.enable_constant_folding:
            return  # Skip constant folding if the flag is False

        # Binary Operations (Addition, Multiplication, etc.)
        if isinstance(node, (AddSubNode, MulDivNode, PowerNode, ModNode, ShiftNode, BitwiseNode, RelationalNode, AndOrNode)):
            left, right = node.leftChild, node.rightChild
            if isinstance(left, NumberNode) and isinstance(right, NumberNode):
                result = self.evaluate_binary_op(left.value, node.value, right.value)
                new_node = NumberNode(result)
                node.replace_self(new_node)

        # Unary Operations (-x, ~x, etc.)
        elif isinstance(node, (UnaryNode, BitwiseNotNode, NotNode)):
            child = node.child
            if isinstance(child, NumberNode):
                result = self._evaluate_unary_op(node.value, child.value)
                new_node = NumberNode(result)
                node.replace_self(new_node)

    def exit_node(self, node: TreeNode) -> None:
        pass

    def evaluate_binary_op(self, left_val, op, right_val):
        """Evaluates binary operations."""
        if op == "+": return left_val + right_val
        if op == "-": return left_val - right_val
        if op == "*": return left_val * right_val
        if op == "/": return left_val / right_val if right_val != 0 else float('inf')
        if op == "%": return left_val % right_val
        if op == "**": return left_val ** right_val
        if op == "&": return left_val & right_val
        if op == "|": return left_val | right_val
        if op == "^": return left_val ^ right_val
        if op == "<<": return left_val << right_val
        if op == ">>": return left_val >> right_val
        if op == "&&": return left_val and right_val
        if op == "||": return left_val or right_val
        if op == "==": return left_val == right_val
        if op == "!=": return left_val != right_val
        if op == "<": return left_val < right_val
        if op == ">": return left_val > right_val
        if op == "<=": return left_val <= right_val
        if op == ">=": return left_val >= right_val

    def _evaluate_unary_op(self, op, value):
        """Evaluates unary operations."""
        if op == "-": return -value
        if op == "~": return ~value
        if op == "!": return not value
        return value

def optimize_ast(ast: AST, enable_constant_folding=True):
    """Applies constant folding optimization to the entire AST."""
    visitor = ConstantFoldingVisitor(enable_constant_folding)
    ast.accept_visitor(visitor)