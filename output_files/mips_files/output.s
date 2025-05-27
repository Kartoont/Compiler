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
	.frame	$sp,32,$ra
	.mask 	0x80000000,-4
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	.set	noat
# %bb.0:                                # %entry
	addiu	$sp, $sp, -32
	.cfi_def_cfa_offset 32
	sw	$ra, 28($sp)                    # 4-byte Folded Spill
	.cfi_offset 31, -4
	addiu	$1, $zero, 5
	sw	$1, 24($sp)
	jal	does_not_change_value_via_address
	addiu	$4, $zero, 5
	sw	$2, 20($sp)
	addiu	$2, $zero, 0
	lw	$ra, 28($sp)                    # 4-byte Folded Reload
	li $v0, 10

	syscall
	addiu	$sp, $sp, 32
	.set	at
	.set	macro
	.set	reorder
	.end	main
$func_end0:
	.size	main, ($func_end0)-main
	.cfi_endproc
                                        # -- End function
	.globl	does_not_change_value_via_address # -- Begin function does_not_change_value_via_address
	.p2align	2
	.type	does_not_change_value_via_address,function
	.set	nomicromips
	.set	nomips16
	.ent	does_not_change_value_via_address
does_not_change_value_via_address:      # does_not_change_value_via_address
	.cfi_startproc
	.frame	$sp,8,$ra
	.mask 	0x00000000,0
	.fmask	0x00000000,0
	.set	noreorder
	.set	nomacro
	.set	noat
# %bb.0:                                # %entry
	addiu	$sp, $sp, -8
	.cfi_def_cfa_offset 8
	addiu	$1, $zero, 20
	sw	$1, 4($sp)
	addiu	$2, $zero, 20
	jr	$ra
	addiu	$sp, $sp, 8
	.set	at
	.set	macro
	.set	reorder
	.end	does_not_change_value_via_address
$func_end1:
	.size	does_not_change_value_via_address, ($func_end1)-does_not_change_value_via_address
	.cfi_endproc
                                        # -- End function
	.section	".note.GNU-stack","",progbits
	.text
