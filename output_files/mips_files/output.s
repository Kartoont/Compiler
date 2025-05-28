	.text
	.abicalls
	.option	pic0
	.section	.mdebug.abi32,"",@progbits
	.nan	legacy
	.text
	.file	"output.ll"
	.section	.rodata.cst8,"aM",@progbits,8
	.p2align	3                               # -- Begin function main
$CPI0_0:
	.8byte	0x40179999a0000000              # double 5.9000000953674316
	.text
	.globl	main
	.p2align	2
	.type	main,@function
	.set	nomicromips
	.set	nomips16
	.ent	main
main:                                   # @main
	.cfi_startproc
	.frame	$sp,48,$ra
	.mask 	0x80030000,-4
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	.set	noat
# %bb.0:                                # %entry
	addiu	$sp, $sp, -48
	.cfi_def_cfa_offset 48
	sw	$ra, 44($sp)                    # 4-byte Folded Spill
	sw	$17, 40($sp)                    # 4-byte Folded Spill
	sw	$16, 36($sp)                    # 4-byte Folded Spill
	.cfi_offset 31, -4
	.cfi_offset 17, -8
	.cfi_offset 16, -12
	lui	$1, 16572
	ori	$1, $1, 52429
	sw	$1, 32($sp)
	lui	$1, %hi($printf_fmt_0)
	addiu	$4, $1, %lo($printf_fmt_0)
	lui	$1, %hi($CPI0_0)
	ldc1	$f0, %lo($CPI0_0)($1)
	mfhc1	$6, $f0
	jal	printf
	mfc1	$7, $f0
	lui	$1, 16800
	sw	$1, 28($sp)
	lui	$1, 16672
	sw	$1, 24($sp)
	lui	$1, %hi($printf_fmt_1)
	addiu	$4, $1, %lo($printf_fmt_1)
	addiu	$16, $sp, 24
	ori	$17, $16, 4
	move	$5, $16
	jal	printf
	move	$6, $17
	lui	$1, %hi($printf_fmt_2)
	addiu	$4, $1, %lo($printf_fmt_2)
	lui	$1, 16928
	lui	$2, 16880
	sw	$2, 24($sp)
	sw	$1, 28($sp)
	sw	$16, 16($sp)
	move	$5, $16
	jal	printf
	move	$6, $17
	lui	$1, %hi($printf_fmt_3)
	addiu	$4, $1, %lo($printf_fmt_3)
	move	$5, $16
	jal	printf
	move	$6, $17
	addiu	$2, $zero, 0
	lw	$16, 36($sp)                    # 4-byte Folded Reload
	lw	$17, 40($sp)                    # 4-byte Folded Reload
	lw	$ra, 44($sp)                    # 4-byte Folded Reload
	jr	$ra
	addiu	$sp, $sp, 48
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
	.asciz	"Float value: %f\n"
	.size	$printf_fmt_0, 17

	.type	$printf_fmt_1,@object           # @printf_fmt_1
	.p2align	4
$printf_fmt_1:
	.asciz	"Point p1: (%f, %f)\n"
	.size	$printf_fmt_1, 20

	.type	$printf_fmt_2,@object           # @printf_fmt_2
	.p2align	4
$printf_fmt_2:
	.asciz	"Point p2: (%f, %f)\n"
	.size	$printf_fmt_2, 20

	.type	$printf_fmt_3,@object           # @printf_fmt_3
	.p2align	4
$printf_fmt_3:
	.asciz	"Point p1 after p2 modification: (%f, %f)\n"
	.size	$printf_fmt_3, 42

	.ident	"Ubuntu clang version 14.0.0-1ubuntu1"
	.section	".note.GNU-stack","",@progbits
	.text
