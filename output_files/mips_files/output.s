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
	.frame	$sp,64,$ra
	.mask 	0x80000000,-4
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	.set	noat
# %bb.0:                                # %entry
	addiu	$sp, $sp, -64
	.cfi_def_cfa_offset 64
	sw	$ra, 60($sp)                    # 4-byte Folded Spill
	.cfi_offset 31, -4
	addiu	$1, $zero, 2
	addiu	$2, $sp, 24
	addiu	$3, $zero, 1
	addiu	$4, $sp, 48
	sw	$4, 40($sp)
	sw	$3, 48($sp)
	sw	$2, 16($sp)
	sw	$1, 24($sp)
	sw	$2, 52($sp)
	lui	$1, 26725
	ori	$1, $1, 24932
	sw	$1, 56($sp)
	lui	$1, 29541
	ori	$1, $1, 25455
	sw	$1, 32($sp)
	lui	$1, %hi($printf_fmt_0)
	addiu	$4, $1, %lo($printf_fmt_0)
	jal	printf
	addiu	$5, $2, 8
	lw	$1, 40($sp)
	lui	$2, %hi($printf_fmt_1)
	addiu	$4, $2, %lo($printf_fmt_1)
	jal	printf
	addiu	$5, $1, 8
	lui	$1, %hi($printf_fmt_2)
	addiu	$4, $1, %lo($printf_fmt_2)
	lw	$1, 40($sp)
	lw	$5, 0($1)
	jal	printf
	nop
	lui	$1, %hi($printf_fmt_3)
	addiu	$4, $1, %lo($printf_fmt_3)
	lw	$1, 16($sp)
	lw	$5, 0($1)
	jal	printf
	nop
	addiu	$2, $zero, 0
	lw	$ra, 60($sp)                    # 4-byte Folded Reload
	jr	$ra
	addiu	$sp, $sp, 64
	.set	at
	.set	macro
	.set	reorder
	.end	main
$func_end0:
	.size	main, ($func_end0)-main
	.cfi_endproc
                                        # -- End function
	.type	struct_ListNode,@object         # @struct_ListNode
	.local	struct_ListNode
	.comm	struct_ListNode,12,8
	.type	$printf_fmt_0,@object           # @printf_fmt_0
	.section	.rodata,"a",@progbits
	.p2align	4
$printf_fmt_0:
	.asciz	"Second node name: %s\n"
	.size	$printf_fmt_0, 22

	.type	$printf_fmt_1,@object           # @printf_fmt_1
	.p2align	4
$printf_fmt_1:
	.asciz	"First node name: %s\n"
	.size	$printf_fmt_1, 21

	.type	$printf_fmt_2,@object           # @printf_fmt_2
	.p2align	4
$printf_fmt_2:
	.asciz	"First node value: %d\n"
	.size	$printf_fmt_2, 22

	.type	$printf_fmt_3,@object           # @printf_fmt_3
	.p2align	4
$printf_fmt_3:
	.asciz	"Second node value: %d\n"
	.size	$printf_fmt_3, 23

	.ident	"Ubuntu clang version 14.0.0-1ubuntu1"
	.section	".note.GNU-stack","",@progbits
	.text
