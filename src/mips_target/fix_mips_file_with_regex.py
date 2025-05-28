import re

def fix_content(content):
    content = re.sub(r'@', '', content)      # strip stray '@' chars
    content = fix_directives(content)        # handle directives first
    content = fix_p2align(content)           # align → .align
    content = fix_asciz(content)             # .asciz → .asciiz
    content = fix_hi_lo(content)             # %hi/%lo pair → la
    content = fix_puts(content)              # translate `puts` calls
    content = strip_align(content)           # clean up any .align left
    content = fix_jr_ra(content)             # graceful program exit
    content = fix_jal_delay_slot(content)    # argument-loads vóór jal (optioneel)
    content = fix_jr_delay_slot(content)     # return‑value move vóór jr (optioneel)
    content = fix_printf(content)            # ZORG DAT DIT ALTIJD NA JAL EN JR DELAY KOMT (ivm met argument list laden in registers) for some reason plaatst llc dit na de jal??
    # Compress any excessive blank lines that were introduced
    content = re.sub(r'\n\s*\n+', '\n', content)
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

def fix_puts(content):
    """
    Replace simple `puts` calls with MARS syscalls.

        la   $a0,label
        jal  puts

    becomes

        # jal puts
        li   $v0,4
        syscall
        li   $v0,11
        li   $a0,10      # newline
        syscall
    """
    lines = content.splitlines()
    new_lines = []
    i = 0
    while i < len(lines):
        line = lines[i]
        m_jal = re.match(r'(\s*)jal\s+puts\b', line)
        if m_jal:
            indent = m_jal.group(1)
            # Comment the original `jal puts`
            new_lines.append(f"{indent}# {line.lstrip()}")
            # Print the already‑loaded string
            new_lines.append(f"{indent}li $v0, 4")
            new_lines.append(f"{indent}syscall")
            # Print newline char to mimic puts
            new_lines.append(f"{indent}li $v0, 11")
            new_lines.append(f"{indent}li $a0, 10")
            new_lines.append(f"{indent}syscall")
            i += 1
            continue
        new_lines.append(line)
        i += 1
    return "\n".join(new_lines)

def fix_hi_lo(content):
    """
    Replace the 2‑instruction %hi/%lo address‑load sequence with the single
    `la` pseudo‑instruction that MARS understands.

        lui   $t0,%hi(label)
        addiu $t1,$t0,%lo(label)

    ➜     la    $t1,label
    """
    pattern = re.compile(
        r'^(?P<indent>\s*)lui\s+(?P<reg>\$\w+),\s*%hi\((?P<sym>[\w$]+)\)\s*\n'
        r'(?P=indent)addiu\s+(?P<dest>\$\w+),\s*(?P=reg),\s*%lo\((?P=sym)\)',
        flags=re.MULTILINE
    )

    def _repl(m):
        return f"{m.group('indent')}la {m.group('dest')}, {m.group('sym')}"

    # First handle the simple back‑to‑back %hi/%lo load sequence.
    content = pattern.sub(_repl, content)

    # Handle the case where a function call (e.g. `jal puts`) sits between the
    # `lui` and `addiu` that form the address‑load pair.  We collapse this
    # to a single `la` and move it *before* the call so the argument is set
    # up correctly for the callee.
    pattern_call = re.compile(
        r'^(?P<indent>\s*)lui\s+(?P<tmp>\$\w+),\s*%hi\((?P<sym>[\w$]+)\)\s*\n'
        r'(?P=indent)(?P<jal>jal\s+\w+[^\n]*?)\n'
        r'(?P=indent)addiu\s+(?P<dest>\$\w+),\s*(?P=tmp),\s*%lo\((?P=sym)\)',
        flags=re.MULTILINE
    )

    def _repl_call(m):
        # Result:
        #     la   $dest,sym
        #     jal  foo
        return (
            f"{m.group('indent')}la {m.group('dest')}, {m.group('sym')}\n"
            f"{m.group('indent')}{m.group('jal')}"
        )

    content = pattern_call.sub(_repl_call, content)
    # Handle a %hi/%lo pair separated only by comment lines.
    pattern_cmt = re.compile(
        r'^(?P<indent>\s*)lui\s+(?P<tmp>\$\w+),\s*%hi\((?P<sym>[\w$]+)\)\s*\n'
        r'(?:\s*#.*\n)*'
        r'(?P=indent)addiu\s+(?P<dest>\$\w+),\s*\$\w+,\s*%lo\((?P=sym)\)',
        flags=re.MULTILINE
    )
    content = pattern_cmt.sub(lambda m: f"{m.group('indent')}la {m.group('dest')}, {m.group('sym')}", content)
    return content


def fix_p2align(content):
    """
    GNU `.p2align` is either for code alignment or data padding.
    MARS chokes on any alignment directive in the text segment, and
    it doesn’t really need the data padding.  We therefore *delete*
    every `.p2align …` line.
    """
    return re.sub(r'^\s*\.p2align\b.*$', '', content, flags=re.MULTILINE)

def strip_align(content):
    """
    Remove stray `.align` directives that (after previous passes) sit in the
    text segment and would otherwise raise “.align directive cannot appear in
    text segment”.
    """
    return re.sub(r'^\s*\.align\b.*$', '', content, flags=re.MULTILINE)

def fix_asciz(content):
    """
    Change `.asciz` (GNU) to `.asciiz` (MARS).
    """
    return re.sub(r'\.asciz\b', '.asciiz', content)


def fix_printf(content):
    """
    Translate a very common subset of `printf` calls into plain MARS syscalls
    so that formatted output still appears in the console.
    """
    # 1. Collect data segment and string labels
    data_match = re.search(r'(^\s*\.data\b[\s\S]*?)(?=\s*\.text\b|\Z)',
                           content, flags=re.MULTILINE)
    data_seg = data_match.group(1) if data_match else ""
    str_labels = {}
    if data_seg:
        for m in re.finditer(r'^\s*([\w$.]+):\s*\.(?:asciiz|ascii)\s+"((?:[^"\\]|\\.)*)"',
                             data_seg, flags=re.MULTILINE):
            str_labels[m.group(1)] = m.group(2)

    lines = content.splitlines()
    new_lines = []
    new_data = []
    printf_label_base_ctr = 0

    la_lines_to_comment = {}

    temp_printf_calls = []
    for i, line in enumerate(lines):
        if re.match(r'\s*jal\s+printf\b', line, flags=re.IGNORECASE):
            load_idx = -1
            fmt_label = None
            for back_offset in range(1, 5):  # Look back up to 4 lines for 'la $a0, label'
                cand_idx = i - back_offset
                if cand_idx < 0: break
                cand_line = lines[cand_idx]
                # Match 'la $a0, label' or 'la $4, label' (common argument registers)
                m_load = re.match(r'\s*la\s+\$(?:a0|4),\s*([\w$.]+)', cand_line, flags=re.IGNORECASE)
                if m_load:
                    load_idx = cand_idx
                    fmt_label = m_load.group(1)
                    break

            fmt_raw = str_labels.get(fmt_label) if fmt_label else None
            if fmt_label and fmt_raw is not None and load_idx != -1:  # Check fmt_raw is not None
                temp_printf_calls.append({'jal_idx': i, 'la_idx': load_idx, 'fmt_label': fmt_label, 'fmt_raw': fmt_raw})
                la_lines_to_comment[load_idx] = True

    current_printf_call_idx = 0
    i = 0
    while i < len(lines):
        line = lines[i]

        if la_lines_to_comment.get(i):
            is_associated_with_a_valid_printf = any(
                call['la_idx'] == i for call in temp_printf_calls
            )
            if is_associated_with_a_valid_printf:
                new_lines.append('# ' + line.lstrip())
                i += 1
                continue

        is_jal_to_transform = False
        printf_call_data = None
        if current_printf_call_idx < len(temp_printf_calls) and i == temp_printf_calls[current_printf_call_idx][
            'jal_idx']:
            if la_lines_to_comment.get(temp_printf_calls[current_printf_call_idx]['la_idx']):
                is_jal_to_transform = True
                printf_call_data = temp_printf_calls[current_printf_call_idx]

        if is_jal_to_transform and printf_call_data:
            fmt_label = printf_call_data['fmt_label']
            fmt_raw = printf_call_data['fmt_raw']  # This is from str_labels, so it's m.group(2)

            safe_fmt_label_base = re.sub(r'[$.]', '_', fmt_label)
            if not safe_fmt_label_base:
                safe_fmt_label_base = f"pf_str_{printf_label_base_ctr}"
                printf_label_base_ctr += 1


            literals = fmt_raw.split('%d')

            lit_labels = []
            for piece_idx, piece in enumerate(literals):

                processed_piece = piece.replace('\\\\n', '\\n')
                processed_piece = processed_piece.replace('\\\\t', '\\t')
                processed_piece = processed_piece.replace('\\\\r', '\\r')
                processed_piece = processed_piece.replace('\\\\"', '\\"')
                processed_piece = processed_piece.replace('\\\\\\\\', '\\\\')
                safe_piece = processed_piece.replace('"', '\\"')
                safe_piece = safe_piece.replace('\n', '\\n')
                safe_piece = safe_piece.replace('\t', '\\t')
                safe_piece = safe_piece.replace('\r', '\\r')

                # Only create a label and data if the piece is non-empty
                if safe_piece:
                    label = f"__pf_{safe_fmt_label_base}_{piece_idx}"
                    lit_labels.append({'label': label, 'empty': False})
                    new_data.append(f"{label}: .asciiz \"{safe_piece}\"")
                elif piece_idx < len(literals) - 1 or len(
                        literals) == 1:
                    lit_labels.append({'label': None, 'empty': True})

            indent = re.match(r'(\s*)', line).group(0)
            preserve_regs_needed = fmt_raw.count('%d') > 0
            if preserve_regs_needed:
                new_lines.append(f"{indent}move $t0, $a1")
                new_lines.append(f"{indent}move $t1, $a2")
                new_lines.append(f"{indent}move $t2, $a3")

            new_lines.append('# ' + line.lstrip())

            regs_to_print = ['$t0', '$t1', '$t2']
            num_placeholders = fmt_raw.count('%d')

            for piece_idx, lit_info in enumerate(lit_labels):
                if not lit_info['empty']:
                    new_lines.append(f"{indent}li $v0, 4")
                    new_lines.append(f"{indent}la $a0, {lit_info['label']}")
                    new_lines.append(f"{indent}syscall")

                if piece_idx < num_placeholders and piece_idx < len(regs_to_print):
                    new_lines.append(f"{indent}li $v0, 1")
                    new_lines.append(f"{indent}move $a0, {regs_to_print[piece_idx]}")
                    new_lines.append(f"{indent}syscall")

            current_printf_call_idx += 1
            i += 1
            continue

        new_lines.append(line)
        i += 1

    # Stitch everything back together
    final_content_lines = []
    if new_data:
        inserted_new_data = False

        data_section_idx = -1
        for idx, l_content in enumerate(new_lines):
            if re.match(r'^\s*\.data\b', l_content, flags=re.IGNORECASE):
                data_section_idx = idx
                break

        if data_section_idx != -1:
            final_content_lines.extend(new_lines[:data_section_idx + 1])
            final_content_lines.extend(new_data)
            final_content_lines.extend(new_lines[data_section_idx + 1:])
            inserted_new_data = True
        else:
            text_section_idx = -1
            for idx, l_content in enumerate(new_lines):
                if re.match(r'^\s*\.text\b', l_content, flags=re.IGNORECASE):
                    text_section_idx = idx
                    break

            if text_section_idx != -1:
                final_content_lines.extend(new_lines[:text_section_idx])
                final_content_lines.append(".data")
                final_content_lines.extend(new_data)
                final_content_lines.extend(new_lines[text_section_idx:])
                inserted_new_data = True
            else:
                final_content_lines.append(".data")
                final_content_lines.extend(new_data)
                final_content_lines.append(".text")
                final_content_lines.extend(new_lines)
                inserted_new_data = True

    if not new_data or not inserted_new_data:
        final_content_lines = new_lines

    return "\n".join(final_content_lines)


def fix_directives(content):
    """
    Remove or translate assembler directives that MARS does not support.
    """
    # 1.  .rodata → .data   (MARS has only .data/.text)
    content = re.sub(
        r'^\s*\.section\s+\.rodata\b.*$',
        '.data',
        content,
        flags=re.MULTILINE
    )
    # 2.  Drop *all* remaining .section lines (debug notes, etc.).
    content = re.sub(r'^\s*\.section\b.*$', '', content, flags=re.MULTILINE)

    # Strip unsupported or diagnostic directives.
    unsupported = (
        'abicalls', 'option', 'nan', 'file', 'type', 'ent',
        'cfi_startproc', 'cfi_endproc', 'cfi_def_cfa_offset', 'cfi_offset',
        'frame', 'mask', 'fmask', 'note\\.GNU-stack', 'size',
        'end', 'mdebug\\.abi32'
    )
    content = re.sub(
        rf'^\s*\.({"|".join(unsupported)})\b.*$',
        '',
        content,
        flags=re.MULTILINE
    )

    # Drop all `.set …` lines (they only trigger “ignored” warnings).
    content = re.sub(r'^\s*\.set\b.*$', '', content, flags=re.MULTILINE)
    return content


def fix_jal_delay_slot(content):
    """
    Zet een enkele argument-load uit het delay-slot vóór de ‘jal’.
    Vrij strikt (alleen addiu/li/lui/la voor $a1–$a3).
    """
    pattern = re.compile(
        r'^(?P<indent>[ \t]*)'
        r'(?P<jal>jal\s+\w+[^\n]*\n)'
        r'(?P<delay>[ \t]*(?:addiu|li|lui|la)\s+\$(?:5|6|7)\b[^\n]*\n)',
        flags=re.MULTILINE
    )
    return pattern.sub(lambda m: f"{m.group('delay')}{m.group('jal')}", content)

def fix_jr_delay_slot(content):
    """
    Move a single instruction that lives in the delay‑slot of ‘jr $ra’
    (almost always the return‑value copy like ‘move $v0, $t0’) to the line
    *before* the jump, so the generated assembly reads naturally without
    relying on branch‑delay semantics.

        jr   $ra
        move $v0, $t0     # delay‑slot

    becomes

        move $v0, $t0
        jr   $ra
    """
    pattern = re.compile(
        r'^(?P<indent>[ \t]*)jr\s+\$ra[^\n]*\n'
        r'(?P<delay>(?P=indent)[ \t]*(?:move|addu|or)\s+\$2,[^\n]*\n)',
        flags=re.MULTILINE
    )
    return pattern.sub(lambda m: f"{m.group('delay')}{m.group('indent')}jr $ra\n", content)