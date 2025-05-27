	.text
	.abicalls
	.option	pic0
	.section	.mdebug.abi32,"",@progbits
	.nan	legacy
	.text
	.file	"output.ll"
	.globl	factorial                       # -- Begin function factorial
	.p2align	2
	.type	factorial,@function
	.set	nomicromips
	.set	nomips16
	.ent	factorial
factorial:                              # @factorial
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
	slti	$1, $4, 2
	beqz	$1, $BB0_2
	sw	$4, 20($sp)
# %bb.1:                                # %"0"
	addiu	$2, $zero, 1
	lw	$16, 24($sp)                    # 4-byte Folded Reload
	lw	$ra, 28($sp)                    # 4-byte Folded Reload
	jr	$ra
	addiu	$sp, $sp, 32
$BB0_2:                                 # %"1"
	lw	$16, 20($sp)
	jal	factorial
	addiu	$4, $16, -1
	mul	$2, $16, $2
	lw	$16, 24($sp)                    # 4-byte Folded Reload
	lw	$ra, 28($sp)                    # 4-byte Folded Reload
	jr	$ra
	addiu	$sp, $sp, 32
	.set	at
	.set	macro
	.set	reorder
	.end	factorial
$func_end0:
	.size	factorial, ($func_end0)-factorial
	.cfi_endproc
                                        # -- End function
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
	addiu	$1, $zero, 5
	sw	$1, 16($sp)
	jal	factorial
	addiu	$4, $zero, 5
	move	$5, $2
	lui	$1, %hi($printf_fmt_2)
	jal	printf
	addiu	$4, $1, %lo($printf_fmt_2)
	addiu	$2, $zero, 0
	lw	$ra, 20($sp)                    # 4-byte Folded Reload
	jr	$ra
	addiu	$sp, $sp, 24
	.set	at
	.set	macro
	.set	reorder
	.end	main
$func_end1:
	.size	main, ($func_end1)-main
	.cfi_endproc
                                        # -- End function
	.type	$printf_fmt_2,@object           # @printf_fmt_2
	.section	.rodata,"a",@progbits
	.p2align	2
$printf_fmt_2:
	.asciz	"5! = %d\n"
	.size	$printf_fmt_2, 9

	.ident	"Ubuntu clang version 14.0.0-1ubuntu1"
	.section	".note.GNU-stack","",@progbits
	.text
