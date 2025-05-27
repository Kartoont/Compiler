import re

def fix_content(content):
    content = re.sub(r'@', '', content)      # strip stray '@' chars
    content = fix_directives(content)        # handle directives first
    content = fix_p2align(content)           # align → .align
    content = fix_asciz(content)             # .asciz → .asciiz
    content = fix_hi_lo(content)             # %hi/%lo pair → la
    content = fix_printf(content)            # strip libc calls
    content = strip_align(content)           # clean up any .align left
    content = fix_jr_ra(content)             # graceful program exit
    content = fix_jal_delay_slot(content)    # argument-loads vóór jal (optioneel)
    content = fix_jr_delay_slot(content)     # return‑value move vóór jr (optioneel)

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

    return pattern.sub(_repl, content)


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
    MARS has no libc, so `jal printf` will fail.  Remove such calls entirely.
    """
    # Drop the actual call
    content = re.sub(r'^\s*jal\s+printf\b.*$', '# jal printf removed', content, flags=re.MULTILINE)

    # Optionally drop the redundant argument‐prep lines that immediately
    # precede the call (lui/addiu or la + li pairs targeting $a0…$a3).
    # We simply comment them out if they are followed by our marker line.
    content = re.sub(
        r'^(?P<lui>\s*(?:lui|la)\b[^\n]*\n'
        r'\s*(?:addiu|li)\b[^\n]*\n'
        r'(?:\s*(?:addiu|li)\b[^\n]*\n){0,2})'
        r'\s*# jal printf removed',
        lambda m: re.sub(r'^(?!\s*#)', '# \\g<0>', m.group('lui'), flags=re.MULTILINE) + '# jal printf removed',
        content,
        flags=re.MULTILINE
    )
    return content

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