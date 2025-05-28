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
	.mask 	0x80030000,-4
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	.set	noat
# %bb.0:                                # %entry
	addiu	$sp, $sp, -32
	.cfi_def_cfa_offset 32
	sw	$ra, 28($sp)                    # 4-byte Folded Spill
	sw	$17, 24($sp)                    # 4-byte Folded Spill
	sw	$16, 20($sp)                    # 4-byte Folded Spill
	.cfi_offset 31, -4
	.cfi_offset 17, -8
	.cfi_offset 16, -12
	lui	$1, %hi($printf_fmt_3)
	addiu	$16, $1, %lo($printf_fmt_3)
	lw	$1, 16($sp)
	bgtz	$1, $BB0_2
	nop
$BB0_1:                                 # %"1_while_body"
                                        # =>This Inner Loop Header: Depth=1
	jal	printf
	move	$4, $16
	lw	$1, 16($sp)
	addiu	$1, $1, 1
	sw	$1, 16($sp)
	lw	$1, 16($sp)
	blez	$1, $BB0_1
	nop
$BB0_2:                                 # %"2_while_end"
	sw	$zero, 16($sp)
	addiu	$17, $zero, 4
	lui	$1, %hi($printf_fmt_11)
	j	$BB0_4
	addiu	$16, $1, %lo($printf_fmt_11)
$BB0_3:                                 # %"7_for_inc"
                                        #   in Loop: Header=BB0_4 Depth=1
	lw	$1, 16($sp)
	addiu	$1, $1, 1
	sw	$1, 16($sp)
$BB0_4:                                 # %"4_while_cond"
                                        # =>This Inner Loop Header: Depth=1
	lw	$1, 16($sp)
	slti	$1, $1, 10
	beqz	$1, $BB0_7
	nop
# %bb.5:                                # %"5_while_body"
                                        #   in Loop: Header=BB0_4 Depth=1
	lw	$1, 16($sp)
	beq	$1, $17, $BB0_3
	nop
# %bb.6:                                # %"9"
                                        #   in Loop: Header=BB0_4 Depth=1
	lw	$5, 16($sp)
	jal	printf
	move	$4, $16
	j	$BB0_3
	nop
$BB0_7:                                 # %"6_while_end"
	addiu	$2, $zero, 0
	lw	$16, 20($sp)                    # 4-byte Folded Reload
	lw	$17, 24($sp)                    # 4-byte Folded Reload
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
	.type	$printf_fmt_3,@object           # @printf_fmt_3
	.section	.rodata,"a",@progbits
	.p2align	4
$printf_fmt_3:
	.asciz	"This should print once\n"
	.size	$printf_fmt_3, 24

	.type	$printf_fmt_11,@object          # @printf_fmt_11
	.p2align	2
$printf_fmt_11:
	.asciz	"%d\n"
	.size	$printf_fmt_11, 4

	.ident	"Ubuntu clang version 14.0.0-1ubuntu1"
	.section	".note.GNU-stack","",@progbits
	.text
