#!/usr/bin/env bash
# compile_all.sh
set -euo pipefail

# Output‑mappen
AST_DIR="output_files/ast_files"
SYMB_DIR="output_files/SymbolTable"
LLVM_DIR="output_files/LLVM_files"
BIN_DIR="output_files/bin_files"
MIPS_DIR="output_files/mips_files"
TEST_DIR="test_files/parser_tests/additional_tests" #PAS DIT AAN NAAR JOUW TESTMAP

mkdir -p "$AST_DIR" "$SYMB_DIR" "$LLVM_DIR" "$BIN_DIR" "$MIPS_DIR"

echo "Verwerken van .c‑bestanden in '$TEST_DIR'…"

# Doorloop alle .c‑bestanden
shopt -s nullglob
for file in "$TEST_DIR"/*.c; do
    filename="$(basename "$file" .c)"

    ast_output="$AST_DIR/$filename.dot"
    symb_output="$SYMB_DIR/$filename.dot"
    llvm_output="$LLVM_DIR/$filename.ll"
    binary_output="$BIN_DIR/$filename"
    mips_output="$MIPS_DIR/$filename.s"

    echo "Compile: $file"

    # Roep de eigen compiler aan
    python -m src.main \
        --input "$file" \
        --render_ast "$ast_output" \
        --render_symb "$symb_output" \
        --target_llvm "$llvm_output" \
        --target_bin "$binary_output" \
        --target_mips "$mips_output" \
         --auto_save || {
        echo "Compilatiefout voor $file"
        continue
    }

done

echo "Alle bestanden verwerkt."