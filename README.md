# Compiler
Writing our own compiler for UA_1001WETCOP_2425 Compilers

## How to run
To run the compiler, you need to have the following installed:
- Python
- Pip

To install the required packages, run the following command inside the root of the project: 

MacOS / Linux (tested on ubuntu):```python -m venv venv && source venv/bin/activate && pip install -r requirements.txt```

Windows:```python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt```

Run the compiler with the following commands:

- Rendering the AST:
```python -m src.main --input input input.c --render_ast ast_output.dot```
- Rendering the symbol table:
```python -m src.main --input input input.c --render_symb symb_output.dot```
- Compile to LLVM:
```python -m src.main --input input input.c --target_llvm output_file.ll```

Note: you can combine the commands, for example:
```python -m src.main --input input input.c --render ast ast output.dot --render symb symb output.dot --target llvm output file.ll```

To test all the test_files in the test_files folder, run the following command:
```python -m src.main --test```

Note: while running the test, only the last test will be rendered to the ast and symbol table (the output files will have the same name and therefor get overwritten.

In case you want to see the ast / symbol table of a specific test file:
Copy/paste the c code in test.c and run the following command:
```python -m src.main --input test.c --render_ast ast_output.dot --render_symb symb_output.dot``` 

Or you could run any file inside the parser_tests directory, for example:
```python -m src.main --input parser_tests/additional_tests/test_file_0.c --render_ast ast_output.dot --render_symb symb_output.dot```

If you want to check the output of some test file with printf or callf, you can run the LLVM file located in output_files/LLVM_files
The command is dependent on the system, but Clang is recommended.
Alternativally you can use lli.

Transforming the c code to an AST happens in CSTtoASTTransformer.py.

AST -> Dot is done in AST.py.

SymbolTable -> Dot is done in SymbolTable.py.

Note: SymbolTable works fine now, but will need change when working with different scopes.

Done by: Mathis De Herdt, Yarne De Block, Toon Mennes
