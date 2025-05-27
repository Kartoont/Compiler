import re

def fix_content(content):
    """
    Fix the MIPS assembly content using regex replacements.
    """

    # Replace @function and @progbits with function and progbits
    content = re.sub(r'@', r'', content)

    # Temporary fix, no idea if it will work for functions
    content = fix_jr_ra(content)

    return content

def fix_jr_ra(content):
    """
    Fix the 'jr $ra' instruction in the main function.
    """
    # Replace 'jr $ra' in the main function with 'li $v0, 10' and 'syscall', preserving indentation
    def repl(match):
        before = match.group(1)
        jr_line = match.group(2)
        indent = re.match(r'(\s*)', jr_line).group(1)
        return f"{before}{indent}li $v0, 10\n{indent}syscall\n"

    main_function_pattern = r'(\s*main:\s*[\s\S]*?)(\n[ \t]*jr\s+\$ra[ \t]*\n)'
    content = re.sub(main_function_pattern, repl, content)
    return content
