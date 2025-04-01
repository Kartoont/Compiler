; ModuleID = "test_files/parser_tests/test_set_1/test_file_14.c"
target triple = "arm64-apple-darwin24.3.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; constintx=98362;
  %".3" = alloca i32, align 4
  store i32 98362, i32* %".3", align 4
  ; constint*x_ptr=&x;
  %".6" = alloca i32*, align 8
  store i32* %".3", i32** %".6", align 8
  ; constint**p=&x_ptr;
  %".9" = alloca i32**, align 8
  store i32** %".6", i32*** %".9", align 8
  ; constint*z=&x;
  %".12" = alloca i32*, align 8
  store i32* %".3", i32** %".12", align 8
  ; constfloata=856.25668;
  %".15" = alloca float, align 4
  store float 0x408ac20da0000000, float* %".15", align 4
  ; constfloat*a_ptr=&a;
  %".18" = alloca float*, align 8
  store float* %".15", float** %".18", align 8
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