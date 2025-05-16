	.text
	.file	"output.ll"
	.globl	main                            # -- Begin function main
	.p2align	4, 0x90
	.type	main,@function
main:                                   # @main
	.cfi_startproc
# %bb.0:                                # %entry
	pushq	%rbx
	.cfi_def_cfa_offset 16
	subq	$400, %rsp                      # imm = 0x190
	.cfi_def_cfa_offset 416
	.cfi_offset %rbx, -16
	xorl	%ebx, %ebx
	movl	$.Lprintf_fmt_0, %edi
	movl	$.Lstr_0, %esi
	movl	$.Lstr_1, %edx
	xorl	%eax, %eax
	callq	printf@PLT
	movl	$.Lprintf_fmt_1, %edi
	movl	$100, %esi
	xorl	%eax, %eax
	callq	printf@PLT
	testb	%bl, %bl
	jne	.LBB0_2
# %bb.1:                                # %"2"
	movl	$.Lprintf_fmt_4, %edi
	xorl	%eax, %eax
	callq	printf@PLT
.LBB0_2:                                # %"3"
	xorl	%eax, %eax
	addq	$400, %rsp                      # imm = 0x190
	.cfi_def_cfa_offset 16
	popq	%rbx
	.cfi_def_cfa_offset 8
	retq
.Lfunc_end0:
	.size	main, .Lfunc_end0-main
	.cfi_endproc
                                        # -- End function
	.type	.Lprintf_fmt_0,@object          # @printf_fmt_0
	.section	.rodata,"a",@progbits
	.p2align	4
.Lprintf_fmt_0:
	.asciz	"Program %s by %s\n"
	.size	.Lprintf_fmt_0, 18

	.type	.Lstr_0,@object                 # @str_0
.Lstr_0:
	.asciz	"1.0"
	.size	.Lstr_0, 4

	.type	.Lstr_1,@object                 # @str_1
.Lstr_1:
	.asciz	"Student"
	.size	.Lstr_1, 8

	.type	.Lprintf_fmt_1,@object          # @printf_fmt_1
.Lprintf_fmt_1:
	.asciz	"Array size: %d\n"
	.size	.Lprintf_fmt_1, 16

	.type	.Lprintf_fmt_4,@object          # @printf_fmt_4
	.p2align	4
.Lprintf_fmt_4:
	.asciz	"Debug mode enabled\n"
	.size	.Lprintf_fmt_4, 20

	.ident	"Ubuntu clang version 14.0.0-1ubuntu1"
	.section	".note.GNU-stack","",@progbits
