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
	.mask 	0x00000000,0
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	.set	noat
# %bb.0:                                # %entry
	addiu	$sp, $sp, -32
	.cfi_def_cfa_offset 32
	addiu	$1, $sp, 4
	addiu	$2, $sp, 24
	addiu	$3, $sp, 28
	sw	$3, 24($sp)
	sw	$2, 16($sp)
	sw	$3, 8($sp)
	sw	$1, 0($sp)
	lui	$1, 1
	ori	$1, $1, 32826
	sw	$1, 28($sp)
	lui	$1, 17494
	ori	$1, $1, 4205
	sw	$1, 4($sp)
	addiu	$2, $zero, 0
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
	.ident	"Ubuntu clang version 14.0.0-1ubuntu1"
	.section	".note.GNU-stack","",@progbits
	.text
