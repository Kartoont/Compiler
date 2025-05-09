#!/usr/bin/env bash
# compile_all.sh
set -euo pipefail

# Output‑mappen
AST_DIR="output_files/AST"
SYMB_DIR="output_files/SymbolTable"
LLVM_DIR="output_files/LLVM_files"
BIN_DIR="output_files/Binaries"
MIPS_DIR="output_files/MIPS"
TEST_DIR="test_files"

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
        --target_llvm "$llvm_output" || {
        echo "Compilatiefout voor $file"
        continue
    }

    # LLVM→native binary (optioneel)
#    if command -v clang >/dev/null 2>&1; then
#        clang "$llvm_output" -o "$binary_output" \
#        && echo "Binary gegenereerd: $binary_output" \
#        || echo "Fout bij compileren van LLVM‑IR naar binary"
#    else
#        echo "clang niet gevonden – binary wordt overgeslagen"
#    fi
#
#    # Placeholder voor MIPS‑back‑end
#    printf '# MIPS‑code voor %s (nog niet geïmplementeerd)\n' "$filename" > "$mips_output"
#    echo "MIPS‑placeholder geschreven: $mips_output"
done

echo "Alle bestanden verwerkt."