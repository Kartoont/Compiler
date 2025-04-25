Is this file, we will list all the features that we have implemented in our project.

Assignment 1:
- Binary operations +, -, *, and /.
- Binary operations >, <, and ==.
- Unary operators + and -.
- Parenthesis to overwrite the order of operations.
- Logical operators &&, ||, and !.
- Comparison operators >=, <=, and !=.
- Binary operator %.
- Shift operators <<, >>.
- Bitwise operators &, |, ~, and ^.
- Abstract syntax tree and visualisation
- Constant folding (e.g., a sub-tree of the AST “3+4” gets replaced by a single node “7”)


Assignment 2:
- Add an int main() { ... } function.
- Extra reserved keywords need to be supported: const, char, int, and float.
- Extra literals: float, integer, character. Scientific notation is not necessary.
- Variables: declarations, definitions, assignments, identifiers in expressions.
- Pointers: declaration, definition, operators * (dereference) and & (address). Smart pointers are
not necessary.
- Const variables. For pointers, only “pointer to const” needs to be supported. The type is const
int*. This means the value pointed to is const. The variable itself can be re-assigned with a
different address.
- Implicit conversions. We consider the order float isRicherThan int isRicherThan char.
Pay attention to warnings.
- Explicit conversions (i.e., the cast operator). Any conversion done this way should not cause a
warning.
- Pointer arithmetic (all of the following need to be implemented):
    - Assignment: p = 0,
    - Addition and subtraction: p - q, p + 2, q - 5, etc. Take the size of the datatype into
    account!
    - Increment, decrement: p++, q--, etc.
    - Comparison: p < end, p >= 0, p == 0, etc.
    Note: this is only relevant for arrays.  
- Increment/Decrement Operations: i++, i--. Both suffix and prefix variants.
- Constant propagation.
- Syntax errors
- Semantic error: Use of undeclared var
- Semantic error: Redeclaration of a variable
- Semantic error: Operations or assignments of incompatible types
- Semantic error: Assignment to an rvalue
- Semantic error: Assignment to a const variable
- Symbol table and visualisation

Optional features:
- Const casting :make it possible to have a non-const pointer to a const value.


Assignment 3:
- Comments: Store comments in the AST, and add them to LLVM IR and MIPS code at the
appropriate line. NOT YET FOR MIPS.
- Comments: Add the original C-code as a comment in the LLVM IR and MIPS code.
- Arrays: simple one dimensional arrays
- Arrays: multi-dimensional arrays.
- Arrays: array initialisation: int arr[3] = {1,2,3}.
- Arrays: Operations on array elements.
- Strings encoded as zero-terminated char-arrays. String literals. Passing strings around as char*.
- Support for IO: printf and scanf that support char* strings. The header stdio.h is treated
as a special instruction that makes printf and scanf available. Including the actual stdio.h
header is not necessary.
- Semantic analysis: Type checking for array types (parameter passing, assignment, indexing).
- Semantic analysis: Checking the length of array initialisers ({ ... }) during assignment.

Additional features:
- Return in main function possible, but not necessary.
- Automatic casting from char to int and back.
- Comments outside main function are ignored.
- Assignment inside of printf is supported.
- Assignment inside of if condition is supported.
- CompoundAssignment (+=, -=, *=, /=)
