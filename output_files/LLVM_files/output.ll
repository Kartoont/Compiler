; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @puts(i8*)
define dso_local i32 @"main"()
{
entry:
  %".2" = alloca i32, align 4
  ; constintx=98362;
  store i32 98362, i32* %".2", align 4
  %".5" = alloca i32*, align 8
  ; constint*x_ptr=&x;
  store i32* %".2", i32** %".5", align 8
  %".8" = alloca i32**, align 8
  ; constint**p=&x_ptr;
  store i32** %".5", i32*** %".8", align 8
  %".11" = alloca i32*, align 8
  ; constint*z=&x;
  store i32* %".2", i32** %".11", align 8
  %".14" = alloca float, align 4
  ; constfloata=856.25668;
  store float 0x408ac20da0000000, float* %".14", align 4
  %".17" = alloca float*, align 8
  ; constfloat*a_ptr=&a;
  store float* %".14", float** %".17", align 8
  ret i32 0
}

!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }