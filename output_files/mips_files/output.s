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
	addiu	$2, $zero, 2
	addiu	$1, $zero, 1
	bnez	$1, $BB0_2
	sw	$2, 16($sp)
# %bb.1:                                # %"0"
	lui	$1, %hi($printf_fmt_3)
	jal	printf
	addiu	$4, $1, %lo($printf_fmt_3)
	j	$BB0_7
	nop
$BB0_2:                                 # %"2"
	lw	$1, 16($sp)
	bne	$1, $2, $BB0_4
	nop
# %bb.3:                                # %"4"
	lui	$1, %hi($printf_fmt_6)
	jal	printf
	addiu	$4, $1, %lo($printf_fmt_6)
	j	$BB0_7
	nop
$BB0_4:                                 # %"5"
	addiu	$1, $zero, 3
	lw	$2, 16($sp)
	bne	$2, $1, $BB0_6
	nop
# %bb.5:                                # %"7"
	lui	$1, %hi($printf_fmt_9)
	jal	printf
	addiu	$4, $1, %lo($printf_fmt_9)
	j	$BB0_7
	nop
$BB0_6:                                 # %"8"
	lui	$1, %hi($printf_fmt_10)
	jal	printf
	addiu	$4, $1, %lo($printf_fmt_10)
$BB0_7:                                 # %"1"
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
	.type	$printf_fmt_3,@object           # @printf_fmt_3
	.section	.rodata,"a",@progbits
	.p2align	2
$printf_fmt_3:
	.asciz	"x is 1\n"
	.size	$printf_fmt_3, 8

	.type	$printf_fmt_6,@object           # @printf_fmt_6
	.p2align	2
$printf_fmt_6:
	.asciz	"x is 2\n"
	.size	$printf_fmt_6, 8

	.type	$printf_fmt_9,@object           # @printf_fmt_9
	.p2align	2
$printf_fmt_9:
	.asciz	"x is 3\n"
	.size	$printf_fmt_9, 8

	.type	$printf_fmt_10,@object          # @printf_fmt_10
	.p2align	4
$printf_fmt_10:
	.asciz	"x is not 1, 2, or 3\n"
	.size	$printf_fmt_10, 21

	.ident	"Ubuntu clang version 14.0.0-1ubuntu1"
	.section	".note.GNU-stack","",@progbits
	.text
