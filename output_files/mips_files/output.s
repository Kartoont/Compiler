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
	lui	$1, %hi($printf_fmt_0)
	jal	printf
	addiu	$4, $1, %lo($printf_fmt_0)
	lui	$1, %hi(scanf_fmt_1)
	addiu	$4, $1, %lo(scanf_fmt_1)
	jal	scanf
	addiu	$5, $sp, 16
	lwc1	$f0, 16($sp)
	lui	$1, %hi($printf_fmt_2)
	addiu	$4, $1, %lo($printf_fmt_2)
	cvt.d.s	$f0, $f0
	mfhc1	$6, $f0
	jal	printf
	mfc1	$7, $f0
	mtc1	$zero, $f0
	lwc1	$f1, 16($sp)
	c.ule.s	$f1, $f0
	bc1t	$BB0_2
	nop
# %bb.1:                                # %"3"
	lui	$1, %hi($printf_fmt_6)
	jal	printf
	addiu	$4, $1, %lo($printf_fmt_6)
	j	$BB0_5
	nop
$BB0_2:                                 # %"5"
	lwc1	$f1, 16($sp)
	c.olt.s	$f1, $f0
	bc1f	$BB0_4
	nop
# %bb.3:                                # %"7"
	lui	$1, %hi($printf_fmt_9)
	jal	printf
	addiu	$4, $1, %lo($printf_fmt_9)
	j	$BB0_5
	nop
$BB0_4:                                 # %"8"
	lui	$1, %hi($printf_fmt_10)
	jal	printf
	addiu	$4, $1, %lo($printf_fmt_10)
$BB0_5:                                 # %"4"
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
	.type	$printf_fmt_0,@object           # @printf_fmt_0
	.section	.rodata,"a",@progbits
	.p2align	4
$printf_fmt_0:
	.asciz	"Enter a floating-point number: "
	.size	$printf_fmt_0, 32

	.type	scanf_fmt_1,@object             # @scanf_fmt_1
	.data
	.globl	scanf_fmt_1
	.p2align	2
scanf_fmt_1:
	.asciz	"%f"
	.size	scanf_fmt_1, 3

	.type	$printf_fmt_2,@object           # @printf_fmt_2
	.section	.rodata,"a",@progbits
	.p2align	4
$printf_fmt_2:
	.asciz	"You entered: %f\n"
	.size	$printf_fmt_2, 17

	.type	$printf_fmt_6,@object           # @printf_fmt_6
	.p2align	4
$printf_fmt_6:
	.asciz	"The number is positive.\n"
	.size	$printf_fmt_6, 25

	.type	$printf_fmt_9,@object           # @printf_fmt_9
	.p2align	4
$printf_fmt_9:
	.asciz	"The number is negative.\n"
	.size	$printf_fmt_9, 25

	.type	$printf_fmt_10,@object          # @printf_fmt_10
	.p2align	4
$printf_fmt_10:
	.asciz	"The number is zero.\n"
	.size	$printf_fmt_10, 21

	.ident	"Ubuntu clang version 14.0.0-1ubuntu1"
	.section	".note.GNU-stack","",@progbits
	.text
