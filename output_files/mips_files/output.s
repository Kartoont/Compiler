	.text
	.abicalls
	.option	pic0
	.section	.mdebug.abi32,"",progbits
	.nan	legacy
	.text
	.file	"output.ll"
	.globl	main                            # -- Begin function main
	.p2align	2
	.type	main,function
	.set	nomicromips
	.set	nomips16
	.ent	main
main:                                   # main
	.cfi_startproc
	.frame	$sp,16,$ra
	.mask 	0x00000000,0
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	.set	noat
# %bb.0:                                # %entry
	addiu	$sp, $sp, -16
	.cfi_def_cfa_offset 16
	addiu	$1, $zero, 20
	sw	$1, 8($sp)
	addiu	$1, $zero, 6
	sw	$1, 12($sp)
	addiu	$1, $sp, 12
	sw	$1, 0($sp)
	addiu	$2, $zero, 0
	li $v0, 10

	syscall
	addiu	$sp, $sp, 16
	.set	at
	.set	macro
	.set	reorder
	.end	main
$func_end0:
	.size	main, ($func_end0)-main
	.cfi_endproc
                                        # -- End function
	.section	".note.GNU-stack","",progbits
	.text
