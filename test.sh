#!/bin/bash

for i in {6..70}
do
    echo "==================== TEST FILE ${i} ======================="
    python3 -m src.main "test_files/parser_tests/test_set_1/test_file_${i}.c"
done