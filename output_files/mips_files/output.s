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
	.frame	$sp,40,$ra
	.mask 	0x80000000,-4
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	.set	noat
# %bb.0:                                # %entry
	addiu	$sp, $sp, -40
	.cfi_def_cfa_offset 40
	sw	$ra, 36($sp)                    # 4-byte Folded Spill
	.cfi_offset 31, -4
	addiu	$1, $zero, 20
	sw	$1, 28($sp)
	addiu	$1, $zero, 10
	sw	$1, 24($sp)
	lui	$1, %hi($printf_fmt_0)
	addiu	$4, $1, %lo($printf_fmt_0)
	addiu	$5, $zero, 10
	jal	printf
	addiu	$6, $zero, 20
	addiu	$1, $sp, 24
	sw	$1, 16($sp)
	addiu	$1, $zero, 40
	sw	$1, 28($sp)
	addiu	$1, $zero, 30
	sw	$1, 24($sp)
	lui	$1, %hi($printf_fmt_1)
	addiu	$4, $1, %lo($printf_fmt_1)
	addiu	$5, $zero, 30
	jal	printf
	addiu	$6, $zero, 40
	lui	$1, %hi($printf_fmt_2)
	lw	$5, 24($sp)
	lw	$6, 28($sp)
	jal	printf
	addiu	$4, $1, %lo($printf_fmt_2)
	addiu	$2, $zero, 0
	lw	$ra, 36($sp)                    # 4-byte Folded Reload
	jr	$ra
	addiu	$sp, $sp, 40
	.set	at
	.set	macro
	.set	reorder
	.end	main
$func_end0:
	.size	main, ($func_end0)-main
	.cfi_endproc
                                        # -- End function
	.type	struct_Point,@object            # @struct_Point
	.local	struct_Point
	.comm	struct_Point,8,8
	.type	$printf_fmt_0,@object           # @printf_fmt_0
	.section	.rodata,"a",@progbits
	.p2align	4
$printf_fmt_0:
	.asciz	"Point p1: (%d, %d)\n"
	.size	$printf_fmt_0, 20

	.type	$printf_fmt_1,@object           # @printf_fmt_1
	.p2align	4
$printf_fmt_1:
	.asciz	"Point p2: (%d, %d)\n"
	.size	$printf_fmt_1, 20

	.type	$printf_fmt_2,@object           # @printf_fmt_2
	.p2align	4
$printf_fmt_2:
	.asciz	"Point p1 after p2 modification: (%d, %d)\n"
	.size	$printf_fmt_2, 42

	.ident	"Ubuntu clang version 14.0.0-1ubuntu1"
	.section	".note.GNU-stack","",@progbits
	.text
