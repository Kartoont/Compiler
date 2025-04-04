; ModuleID = "./test_files/parser_tests/test.c"
target triple = "arm64-apple-darwin24.3.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  %".2" = alloca i32, align 4
  %".3" = alloca i32, align 4
  %".4" = alloca i32, align 4
  %".5" = alloca i32, align 4
  %".6" = bitcast [14 x i8]* @"printf_fmt_0" to i8*
  %".7" = load i32, i32* %".4"
  %".8" = load i32, i32* %".5"
  %".9" = call i32 (i8*, ...) @"printf"(i8* %".6", i32 %".7", i32 %".8")
  ; myFunction(5,10);
  ret i32 0
}

@"printf_fmt_0" = global [14 x i8] c"a: %d, b: %d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }