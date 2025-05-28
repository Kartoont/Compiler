import re
import argparse

# --- Globals for fix_printf ---
_printf_new_data_entries = []
_printf_data_label_counter = 0


# --- Helper functions for fix_printf ---
def _extract_data_labels(content):
    data_labels = {}
    label_pattern = re.compile(r"^\s*([\w$.]+):\s*\.(?:asciiz|asciz)\s+\"((?:\\.|[^\"\\])*)\"", re.MULTILINE)
    for match in label_pattern.finditer(content):
        label, string_literal_content = match.groups()
        try:
            decoded_string = string_literal_content.encode('latin-1', 'backslashreplace').decode('unicode_escape')
        except UnicodeDecodeError:
            decoded_string = string_literal_content.replace("\\n", "\n").replace("\\t", "\t").replace("\\\"",
                                                                                                      "\"").replace(
                "\\\\", "\\")
        data_labels[label] = decoded_string
    return data_labels


def _add_printf_data_string(text_content):
    global _printf_data_label_counter, _printf_new_data_entries
    if not text_content: return None
    # prospective_string_literal = f'"{text_content.replace("\\", "\\\\").replace("\"", "\\\"").replace("\n", "\\n").replace("\t", "\\t")}"'
    escaped = text_content.replace("\\", "\\\\").replace("\"", "\\\"").replace("\n", "\\n").replace("\t", "\\t")
    prospective_string_literal = f'"{escaped}"'
    for existing_label, existing_string_val_in_quotes in _printf_new_data_entries:
        if existing_string_val_in_quotes == prospective_string_literal: return existing_label
    label = f"$Lstr_printf_{_printf_data_label_counter}"
    _printf_data_label_counter += 1
    _printf_new_data_entries.append((label, prospective_string_literal))
    return label


# --- Your existing fix_... functions ---
def fix_jr_ra(content):
    def repl(match):
        before = match.group(1)
        jr_line = match.group(2)
        indent = re.match(r'(\s*)', jr_line).group(1)
        return f"{before}{indent}li $v0, 10\n{indent}syscall\n"

    main_function_pattern = r'(\s*main:\s*[\s\S]*?)(\n[ \t]*jr\s+\$ra[ \t]*\n)'
    return re.sub(main_function_pattern, repl, content)


def fix_puts(content):
    lines = content.splitlines()
    new_lines = []
    i = 0
    while i < len(lines):
        line = lines[i]
        m_jal = re.match(r'(\s*)jal\s+puts\b', line)
        if m_jal:
            indent = m_jal.group(1)
            new_lines.extend([f"{indent}# {line.lstrip()}", f"{indent}li $v0, 4", f"{indent}syscall",
                              f"{indent}li $v0, 11", f"{indent}li $a0, 10", f"{indent}syscall"])
            i += 1
            continue
        new_lines.append(line)
        i += 1
    return "\n".join(new_lines)


def fix_hi_lo(content):
    # Find all 'lui $n, %hi(label)' and match with 'addiu $m, $n, %lo(label)' anywhere after, as long as $n is not overwritten
    lines = content.splitlines(keepends=True)
    i = 0
    used = set()
    while i < len(lines):
        line = lines[i]
        m_lui = re.match(r'^(\s*)lui\s+(\$\w+),\s*%hi\(([^)]+)\)', line)
        if m_lui and i not in used:
            indent = m_lui.group(1)
            reg_n = m_lui.group(2)
            label = m_lui.group(3)
            # Search forward for addiu $m, $n, %lo(label)
            j = i + 1
            clobbered = False
            while j < len(lines):
                l2 = lines[j]
                # If $n is overwritten, break
                if re.search(rf'\b{re.escape(reg_n)}\b', l2) and not re.match(rf'^(\s*)addiu\s+\$\w+,\s*{re.escape(reg_n)},\s*%lo\({re.escape(label)}\)', l2):
                    clobbered = True
                    break
                m_addiu = re.match(r'^(\s*)addiu\s+(\$\w+),\s*'+re.escape(reg_n)+r',\s*%lo\('+re.escape(label)+r'\)', l2)
                if m_addiu:
                    reg_m = m_addiu.group(2)
                    # Remove lui and addiu, replace with la $m, label
                    lines[i] = f"{indent}la {reg_m}, {label}\n"
                    lines[j] = ''
                    used.add(i)
                    used.add(j)
                    # Optionally, remove any 'move $m, $n' between i and j
                    for k in range(i+1, j):
                        if re.match(rf'^(\s*)move\s+{re.escape(reg_m)},\s*{re.escape(reg_n)}', lines[k]):
                            lines[k] = ''
                            used.add(k)
                    break
                j += 1
        i += 1
    # Remove any remaining %lo(...) or %hi(...) in la/addiu/lui
    for idx, line in enumerate(lines):
        lines[idx] = re.sub(r'%lo\(([^)]+)\)', r'\1', lines[idx])
        lines[idx] = re.sub(r'%hi\(([^)]+)\)', r'\1', lines[idx])
    return ''.join(lines)


def fix_p2align(content):
    return re.sub(r'^\s*\.p2align\b.*$', '', content, flags=re.MULTILINE)


def strip_align(content):
    return re.sub(r'^\s*\.align\b.*$', '', content, flags=re.MULTILINE)


def fix_asciz(content):
    return re.sub(r'\.asciz\b', '.asciiz', content)


def fix_directives(content):
    content = re.sub(r'^\s*\.section\s+\.rodata\b.*$', '.data', content, flags=re.MULTILINE)
    content = re.sub(r'^\s*\.section\b.*$', '', content, flags=re.MULTILINE)
    unsupported = ('abicalls', 'option', 'nan', 'file', 'type', 'ent', 'cfi_startproc', 'cfi_endproc',
                   'cfi_def_cfa_offset', 'cfi_offset', 'frame', 'mask', 'fmask', 'note\\.GNU-stack',
                   'size', 'end', 'mdebug\\.abi32', 'ident')
    content = re.sub(rf'^\s*\.({"|".join(unsupported)})\b.*$', '', content, flags=re.MULTILINE)
    content = re.sub(r'^\s*\.set\b.*$', '', content, flags=re.MULTILINE)
    # Aggressively remove lines that are *only* .text, to help segment cleanup
    content = re.sub(r'^\s*\.text\s*$', '', content, flags=re.MULTILINE)
    return content


def fix_jal_delay_slot(content):
    # For every unconditional jump, move a single valid delay slot instruction (ignoring comments/blank lines) that immediately follows the jump, before the jump
    lines = content.splitlines(keepends=True)
    new_lines = []
    i = 0
    while i < len(lines):
        line = lines[i]
        m_j = re.match(r'^(\s*)(j(?:al)?\s+[\w$]+)', line)
        if m_j:
            indent = m_j.group(1)
            jump = m_j.group(2)
            # Find the first valid delay slot instruction after the jump
            delay_instr = None
            delay_idx = None
            for offset in range(1, 5):
                idx = i + offset
                if idx >= len(lines):
                    break
                l2 = lines[idx]
                if l2.strip() == '' or l2.strip().startswith('#'):
                    continue
                if re.match(rf'^{indent}(addiu|li|lui|la|lw|move|sw)\s+\$\w+', l2) and not l2.strip().endswith(':'):
                    delay_instr = l2  # use the original line, including its indentation and newline
                    delay_idx = idx
                break
            if delay_instr:
                new_lines.append(delay_instr)
            new_lines.append(f"{indent}{jump}\n")
            # Skip all lines up to and including the delay slot instruction
            if delay_idx is not None:
                i = delay_idx + 1
            else:
                i += 1
            continue
        new_lines.append(line)
        i += 1
    return ''.join(new_lines)


def fix_jr_delay_slot(content):
    pattern = re.compile(
        r'^(?P<indent>[ \t]*)jr\s+\$ra[^\n]*\n'
        r'(?P<delay>(?P=indent)[ \t]*(?:move|addu|or)\s+\$2,[^\n]*\n)',  # $v0 is $2
        flags=re.MULTILINE)
    return pattern.sub(lambda m: f"{m.group('delay').strip()}\n{m.group('indent')}jr $ra", content)


# --- Updated fix_printf function ---
def fix_printf(content):
    global _printf_new_data_entries, _printf_data_label_counter
    _printf_new_data_entries = []
    _printf_data_label_counter = 0

    all_data_labels = _extract_data_labels(content)
    lines = content.splitlines()
    new_code_lines = []
    printf_arg_regs = ["$a1", "$a2", "$a3"]  # MIPS $a1=$5, $a2=$6, $a3=$7

    i = 0
    while i < len(lines):
        line = lines[i]
        match_jal_printf = re.match(r'(\s*)jal\s+printf\b', line)
        if match_jal_printf:
            indent = match_jal_printf.group(1)
            new_code_lines.append(f"{indent}# Original: {line.strip()}")
            format_string_label, format_string_reg = None, None
            # --- Enhanced lookback for format string label ---
            # Try to find move $a0, $reg or move $4, $reg just before jal printf
            move_reg = None
            for k in range(i - 1, max(-1, i - 40), -1):
                if k < 0 or k >= len(lines): continue
                m_move = re.match(r'\s*move\s+\$(?:a0|4),\s*(\$\w+)', lines[k])
                if m_move:
                    move_reg = m_move.group(1)
                    # Now look for la <move_reg>, <label> above
                    for j in range(k - 1, max(-1, k - 40), -1):
                        m_la = re.match(r'\s*la\s+%s,\s*([\w$.]+)' % re.escape(move_reg), lines[j])
                        if m_la:
                            format_string_reg, format_string_label = move_reg, m_la.group(1)
                            break
                    if format_string_label:
                        break
            # If not found, fallback to original la $a0, <label> search
            if not format_string_label:
                for k in range(i - 1, max(-1, i - 40), -1):
                    if k < 0 or k >= len(lines): continue
                    m_la_a0 = re.match(r'\s*(la\s+(\$(?:a0|4)),\s*([\w$.]+))', lines[k])
                    if m_la_a0:
                        format_string_reg, format_string_label = m_la_a0.group(2), m_la_a0.group(3)
                        break

            if not format_string_label or format_string_label not in all_data_labels:
                new_code_lines.append(
                    f"{indent}# ERROR: Printf format string label '{format_string_label or 'NOT_FOUND'}' not found or missing for: {line.strip()}")
                i += 1
                continue

            actual_format_string = all_data_labels[format_string_label]
            new_code_lines.append(f"{indent}# --- Start translated printf: {format_string_label} ---")
            format_parts = re.split(r'(%(?:[disxcf%]))', actual_format_string)

            num_specifiers_processed = 0  # 0-indexed count of %d, %s, %f, %c encountered

            for part in format_parts:
                if not part: continue

                is_specifier_requiring_arg = part in ("%d", "%i", "%f", "%s", "%c")

                if is_specifier_requiring_arg:
                    if num_specifiers_processed < 3:  # Args from $a1, $a2, $a3
                        arg_reg = printf_arg_regs[num_specifiers_processed]
                        if part in ("%d", "%i"):
                            new_code_lines.extend(
                                [f"{indent}move $a0, {arg_reg}  # Arg for {part} from {arg_reg}", f"{indent}li $v0, 1",
                                 f"{indent}syscall"])
                        elif part == "%f":
                            new_code_lines.extend([f"{indent}# Arg for %f from {arg_reg} -> convert",
                                                   f"{indent}mtc1 {arg_reg}, $f0", f"{indent}cvt.s.w $f12, $f0",
                                                   f"{indent}li $v0, 2", f"{indent}syscall"])
                        elif part == "%s":
                            new_code_lines.extend(
                                [f"{indent}move $a0, {arg_reg}  # Arg for {part} from {arg_reg}", f"{indent}li $v0, 4",
                                 f"{indent}syscall"])
                        elif part == "%c":
                            new_code_lines.extend(
                                [f"{indent}move $a0, {arg_reg}  # Arg for {part} from {arg_reg}", f"{indent}li $v0, 11",
                                 f"{indent}syscall"])
                    else:  # Args from stack (for printf_fmt_3 example)
                        # Stack arguments for printf (after $a0-$a3) are pushed by the caller.
                        # For the example `printf_fmt_3`, the 4th total data arg (1st for stack)
                        # is at 16($sp), 5th at 20($sp), etc.
                        # stack_arg_num is 0 for the 1st stack arg (4th total data arg).
                        stack_arg_num = num_specifiers_processed - 3
                        # Offset = base_offset_for_1st_stack_arg + stack_arg_num * 4
                        # This base offset (16 for main in example) is specific to the caller's frame.
                        # This is an assumption based on the provided MIPS for printf_fmt_3.
                        current_stack_offset = 16 + (stack_arg_num * 4)

                        new_code_lines.append(
                            f"{indent}# Loading stack arg {stack_arg_num + 1} (total data arg {num_specifiers_processed + 1}) for {part}")
                        new_code_lines.append(
                            f"{indent}lw $a0, {current_stack_offset}($sp)  # Load from stack for syscall")

                        if part in ("%d", "%i"):
                            new_code_lines.extend(
                                [f"{indent}li $v0, 1         # Print int from stack", f"{indent}syscall"])
                        elif part == "%f":
                            new_code_lines.extend([f"{indent}# Convert int from stack (now in $a0) to float",
                                                   f"{indent}mtc1 $a0, $f0", f"{indent}cvt.s.w $f12, $f0",
                                                   f"{indent}li $v0, 2         # Print float from stack",
                                                   f"{indent}syscall"])
                        elif part == "%s":  # Assuming address was on stack
                            new_code_lines.extend(
                                [f"{indent}li $v0, 4         # Print string from stack", f"{indent}syscall"])
                        elif part == "%c":
                            new_code_lines.extend(
                                [f"{indent}li $v0, 11        # Print char from stack", f"{indent}syscall"])
                    num_specifiers_processed += 1
                elif part == "%%":
                    new_code_lines.extend(
                        [f"{indent}li $a0, 37        # ASCII for '%' ", f"{indent}li $v0, 11", f"{indent}syscall"])
                else:  # Literal part
                    literal_label = _add_printf_data_string(part)
                    if literal_label:
                        new_code_lines.extend(
                            [f"{indent}la $a0, {literal_label}", f"{indent}li $v0, 4", f"{indent}syscall"])
            new_code_lines.append(f"{indent}# --- End translated printf: {format_string_label} ---")
            i += 1
            continue
        new_code_lines.append(line)
        i += 1

    processed_code_body = "\n".join(new_code_lines)

    # Clean the end of the processed body to prevent .asciiz in .text
    body_lines = processed_code_body.splitlines()
    # Remove last line if it's just a ".text" directive
    if body_lines and re.fullmatch(r'\s*\.text\s*', body_lines[-1]):
        body_lines.pop()
    processed_code_body = "\n".join(body_lines)
    # Ensure there's a newline if we popped a line and the body isn't empty now
    if _printf_new_data_entries and processed_code_body and not processed_code_body.endswith("\n"):
        processed_code_body += "\n"

    new_data_string = ""
    if _printf_new_data_entries:
        new_data_string += "\n.data # Data for printf literals\n"
        for label, string_literal in _printf_new_data_entries:
            new_data_string += f"{label}:\n    .asciiz {string_literal}\n"

    final_code = processed_code_body + new_data_string
    return final_code


# --- Main fix_content function (Updated) ---
def fix_content(content):
    content = re.sub(r'@', '', content)
    content = fix_directives(content)
    content = fix_p2align(content)
    content = fix_asciz(content)
    # Move fix_hi_lo after fix_jal_delay_slot
    content = fix_jal_delay_slot(content)
    content = fix_hi_lo(content)
    content = fix_puts(content)
    content = fix_printf(content)
    content = strip_align(content)
    content = fix_jr_ra(content)
    content = fix_jr_delay_slot(content)
    content = re.sub(r'\n\s*\n+', '\n\n', content)
    # Ensure a single newline at the very end of the file
    final_content = content.strip()
    if final_content:  # Add newline only if there's content
        final_content += "\n"
    return final_content

