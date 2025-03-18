#!/bin/bash

for i in {6..60}
do
    echo "==================== TEST FILE ${i} ======================="
    gcc -ansi -pedantic "test_files/parser_tests/test_set_1/test_file_${i}.c"
done