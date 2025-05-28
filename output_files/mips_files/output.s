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
	addiu	$1, $zero, 7
	sw	$1, 16($sp)
	addiu	$1, $zero, 6
	sw	$1, 20($sp)
	lui	$1, %hi($printf_fmt_0)
	addiu	$16, $1, %lo($printf_fmt_0)
	move	$4, $16
	addiu	$5, $zero, 6
	jal	printf
	addiu	$6, $zero, 7
	addiu	$1, $zero, 10
	sw	$1, 20($sp)
	addiu	$1, $zero, 20
	sw	$1, 16($sp)
	move	$4, $16
	addiu	$5, $zero, 10
	jal	printf
	addiu	$6, $zero, 20
	addiu	$2, $zero, 0
	lw	$16, 24($sp)                    # 4-byte Folded Reload
	lw	$ra, 28($sp)                    # 4-byte Folded Reload
	jr	$ra
	addiu	$sp, $sp, 32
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
	.asciz	"Point p1: (%d, %d)\n"
	.size	$printf_fmt_0, 20

	.ident	"Ubuntu clang version 14.0.0-1ubuntu1"
	.section	".note.GNU-stack","",@progbits
	.text
