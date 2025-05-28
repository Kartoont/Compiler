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
	.frame	$fp,32,$ra
	.mask 	0xc0070000,-4
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	.set	noat
# %bb.0:                                # %entry
	addiu	$sp, $sp, -32
	.cfi_def_cfa_offset 32
	sw	$ra, 28($sp)                    # 4-byte Folded Spill
	sw	$fp, 24($sp)                    # 4-byte Folded Spill
	sw	$18, 20($sp)                    # 4-byte Folded Spill
	sw	$17, 16($sp)                    # 4-byte Folded Spill
	sw	$16, 12($sp)                    # 4-byte Folded Spill
	.cfi_offset 31, -4
	.cfi_offset 30, -8
	.cfi_offset 18, -12
	.cfi_offset 17, -16
	.cfi_offset 16, -20
	move	$fp, $sp
	.cfi_def_cfa_register 30
	sw	$zero, 8($fp)
	lui	$1, %hi($printf_fmt_6)
	j	$BB0_2
	addiu	$16, $1, %lo($printf_fmt_6)
$BB0_1:                                 # %"5_while_end"
                                        #   in Loop: Header=BB0_2 Depth=1
	lw	$1, 8($fp)
	addiu	$1, $1, 1
	sw	$1, 8($fp)
$BB0_2:                                 # %"0_while_cond"
                                        # =>This Loop Header: Depth=1
                                        #     Child Loop BB0_4 Depth 2
	lw	$1, 8($fp)
	slti	$1, $1, 3
	beqz	$1, $BB0_6
	nop
# %bb.3:                                # %"1_while_body"
                                        #   in Loop: Header=BB0_2 Depth=1
	move	$1, $sp
	addiu	$17, $1, -8
	move	$sp, $17
	sw	$zero, -8($1)
$BB0_4:                                 # %"3_while_cond"
                                        #   Parent Loop BB0_2 Depth=1
                                        # =>  This Inner Loop Header: Depth=2
	lw	$1, 0($17)
	slti	$1, $1, 2
	beqz	$1, $BB0_1
	nop
# %bb.5:                                # %"4_while_body"
                                        #   in Loop: Header=BB0_4 Depth=2
	lw	$6, 0($17)
	lw	$5, 8($fp)
	addiu	$sp, $sp, -16
	jal	printf
	move	$4, $16
	addiu	$sp, $sp, 16
	lw	$1, 0($17)
	addiu	$1, $1, 1
	j	$BB0_4
	sw	$1, 0($17)
$BB0_6:                                 # %"2_while_end"
	move	$1, $sp
	addiu	$17, $1, -8
	move	$sp, $17
	sw	$zero, -8($1)
	lui	$1, %hi($printf_fmt_14)
	addiu	$16, $1, %lo($printf_fmt_14)
$BB0_7:                                 # %"7_while_cond"
                                        # =>This Loop Header: Depth=1
                                        #     Child Loop BB0_9 Depth 2
	lw	$1, 0($17)
	slti	$1, $1, 2
	beqz	$1, $BB0_11
	nop
# %bb.8:                                # %"8_while_body"
                                        #   in Loop: Header=BB0_7 Depth=1
	move	$1, $sp
	addiu	$18, $1, -8
	move	$sp, $18
	sw	$zero, -8($1)
$BB0_9:                                 # %"11"
                                        #   Parent Loop BB0_7 Depth=1
                                        # =>  This Inner Loop Header: Depth=2
	lw	$6, 0($18)
	lw	$5, 0($17)
	addiu	$sp, $sp, -16
	jal	printf
	move	$4, $16
	lw	$1, 0($18)
	addiu	$1, $1, 1
	sw	$1, 0($18)
	slti	$1, $1, 2
	bnez	$1, $BB0_9
	addiu	$sp, $sp, 16
# %bb.10:                               # %"13"
                                        #   in Loop: Header=BB0_7 Depth=1
	lw	$1, 0($17)
	addiu	$1, $1, 1
	j	$BB0_7
	sw	$1, 0($17)
$BB0_11:                                # %"9_while_end"
	move	$1, $sp
	addiu	$17, $1, -8
	move	$sp, $17
	sw	$zero, -8($1)
	lui	$1, %hi($printf_fmt_22)
	j	$BB0_13
	addiu	$16, $1, %lo($printf_fmt_22)
$BB0_12:                                # %"20_while_end"
                                        #   in Loop: Header=BB0_13 Depth=1
	lw	$1, 0($17)
	addiu	$1, $1, 1
	sw	$1, 0($17)
	slti	$1, $1, 2
	beqz	$1, $BB0_16
	nop
$BB0_13:                                # %"15"
                                        # =>This Loop Header: Depth=1
                                        #     Child Loop BB0_14 Depth 2
	move	$1, $sp
	addiu	$18, $1, -8
	move	$sp, $18
	sw	$zero, -8($1)
$BB0_14:                                # %"18_while_cond"
                                        #   Parent Loop BB0_13 Depth=1
                                        # =>  This Inner Loop Header: Depth=2
	lw	$1, 0($18)
	slti	$1, $1, 2
	beqz	$1, $BB0_12
	nop
# %bb.15:                               # %"19_while_body"
                                        #   in Loop: Header=BB0_14 Depth=2
	lw	$6, 0($18)
	lw	$5, 0($17)
	addiu	$sp, $sp, -16
	jal	printf
	move	$4, $16
	addiu	$sp, $sp, 16
	lw	$1, 0($18)
	addiu	$1, $1, 1
	j	$BB0_14
	sw	$1, 0($18)
$BB0_16:                                # %"17"
	addiu	$2, $zero, 0
	move	$sp, $fp
	lw	$16, 12($sp)                    # 4-byte Folded Reload
	lw	$17, 16($sp)                    # 4-byte Folded Reload
	lw	$18, 20($sp)                    # 4-byte Folded Reload
	lw	$fp, 24($sp)                    # 4-byte Folded Reload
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
	.type	$printf_fmt_6,@object           # @printf_fmt_6
	.section	.rodata,"a",@progbits
	.p2align	4
$printf_fmt_6:
	.asciz	"Nested while: i=%d, j=%d\n"
	.size	$printf_fmt_6, 26

	.type	$printf_fmt_14,@object          # @printf_fmt_14
	.p2align	4
$printf_fmt_14:
	.asciz	"For-do-while: x=%d, y=%d\n"
	.size	$printf_fmt_14, 26

	.type	$printf_fmt_22,@object          # @printf_fmt_22
	.p2align	4
$printf_fmt_22:
	.asciz	"Do-while-for: a=%d, i=%d\n"
	.size	$printf_fmt_22, 26

	.ident	"Ubuntu clang version 14.0.0-1ubuntu1"
	.section	".note.GNU-stack","",@progbits
	.text
