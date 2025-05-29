	.text
	.abicalls
	.option	pic0
	.section	.mdebug.abi32,"",@progbits
	.nan	legacy
	.text
	.file	"output.ll"
	.globl	main                            # -- Begin function main
	.p2align	2
	.type	main,@function
	.set	nomicromips
	.set	nomips16
	.ent	main
main:                                   # @main
	.cfi_startproc
	.frame	$sp,24,$ra
	.mask 	0x80000000,-4
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	.set	noat
# %bb.0:                                # %entry
	addiu	$sp, $sp, -24
	.cfi_def_cfa_offset 24
	sw	$ra, 20($sp)                    # 4-byte Folded Spill
	.cfi_offset 31, -4
	addiu	$1, $zero, 8
	sw	$1, 16($sp)
	jal	reverseCountWithConst
	addiu	$4, $zero, 8
	addiu	$1, $zero, 3
	sw	$1, 16($sp)
	jal	reverseCountWithConst
	addiu	$4, $zero, 3
	addiu	$2, $zero, 0
	lw	$ra, 20($sp)                    # 4-byte Folded Reload
	jr	$ra
	addiu	$sp, $sp, 24
	.set	at
	.set	macro
	.set	reorder
	.end	main
$func_end0:
	.size	main, ($func_end0)-main
	.cfi_endproc
                                        # -- End function
	.globl	reverseCountWithConst           # -- Begin function reverseCountWithConst
	.p2align	2
	.type	reverseCountWithConst,@function
	.set	nomicromips
	.set	nomips16
	.ent	reverseCountWithConst
reverseCountWithConst:                  # @reverseCountWithConst
	.cfi_startproc
	.frame	$sp,32,$ra
	.mask 	0x80010000,-4
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	.set	noat
# %bb.0:                                # %entry
	addiu	$sp, $sp, -32
	.cfi_def_cfa_offset 32
	sw	$ra, 28($sp)                    # 4-byte Folded Spill
	sw	$16, 24($sp)                    # 4-byte Folded Spill
	.cfi_offset 31, -4
	.cfi_offset 16, -8
	addiu	$1, $zero, 10
	sw	$1, 16($sp)
	sw	$4, 20($sp)
	lui	$1, %hi($printf_fmt_5)
	j	$BB1_2
	addiu	$16, $1, %lo($printf_fmt_5)
$BB1_1:                                 # %"4"
                                        #   in Loop: Header=BB1_2 Depth=1
	lw	$1, 16($sp)
	addiu	$1, $1, -1
	sw	$1, 16($sp)
$BB1_2:                                 # %"0_while_cond"
                                        # =>This Inner Loop Header: Depth=1
	lw	$1, 16($sp)
	blez	$1, $BB1_5
	nop
# %bb.3:                                # %"1_while_body"
                                        #   in Loop: Header=BB1_2 Depth=1
	lw	$1, 20($sp)
	lw	$2, 16($sp)
	beq	$2, $1, $BB1_1
	nop
# %bb.4:                                # %"3"
                                        #   in Loop: Header=BB1_2 Depth=1
	lw	$5, 16($sp)
	jal	printf
	move	$4, $16
	j	$BB1_1
	nop
$BB1_5:                                 # %"2_while_end"
	lw	$16, 24($sp)                    # 4-byte Folded Reload
	lw	$ra, 28($sp)                    # 4-byte Folded Reload
	jr	$ra
	addiu	$sp, $sp, 32
	.set	at
	.set	macro
	.set	reorder
	.end	reverseCountWithConst
$func_end1:
	.size	reverseCountWithConst, ($func_end1)-reverseCountWithConst
	.cfi_endproc
                                        # -- End function
	.type	$printf_fmt_5,@object           # @printf_fmt_5
	.section	.rodata,"a",@progbits
	.p2align	2
$printf_fmt_5:
	.asciz	"%d\n"
	.size	$printf_fmt_5, 4

	.ident	"Ubuntu clang version 14.0.0-1ubuntu1"
	.section	".note.GNU-stack","",@progbits
	.text
