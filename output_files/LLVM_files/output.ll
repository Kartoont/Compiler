; ModuleID = "test_files/parser_tests/function_tests/function_tests_5.c"
target triple = "arm64-apple-darwin24.4.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"does_not_change_value_via_address"(i32 %"n")
{
entry:
  %"n.1" = alloca i32, align 4
  store i32 %"n", i32* %"n.1"
  store i32 20, i32* %"n.1"
  %".5" = load i32, i32* %"n.1"
  ret i32 %".5"
}

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca i32, align 4
  store i32 5, i32* %".2", align 4
  %".4" = bitcast [28 x i8]* @"printf_fmt_0" to i8*
  %".5" = load i32, i32* %".2"
  %".6" = call i32 (i8*, ...) @"printf"(i8* %".4", i32 %".5")
  %".7" = alloca i32, align 4
  %".8" = load i32, i32* %".2"
  %".9" = call i32 @"does_not_change_value_via_address"(i32 %".8")
  store i32 %".9", i32* %".7", align 4
  %".11" = bitcast [27 x i8]* @"printf_fmt_1" to i8*
  %".12" = load i32, i32* %".2"
  %".13" = call i32 (i8*, ...) @"printf"(i8* %".11", i32 %".12")
  ret i32 0
}

@"printf_fmt_0" = global [28 x i8] c"Before does_not_change: %d\0a\00"
@"printf_fmt_1" = global [27 x i8] c"After does_not_change: %d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }