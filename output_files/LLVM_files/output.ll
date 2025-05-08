; ModuleID = "./test_files/parser_tests/test.c"
target triple = "arm64-apple-darwin24.4.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

@"x" = internal global i32 5
@"y" = internal global [4 x i32] [i32 1, i32 2, i32 3, i32 4]
define dso_local i32 @"main"()
{
entry:
  ; // assign y[2] to k
  %".3" = alloca i32, align 4
  ; intk=y[2];
  %".4" = getelementptr [4 x i32], [4 x i32]* @"y", i32 0, i32 2
  %".5" = load i32, i32* %".4"
  store i32 %".5", i32* %".3", align 4
  %".8" = bitcast [22 x i8]* @"printf_fmt_0" to i8*
  ; printf(\"Enter an integer: %d\n\",k);
  %".9" = load i32, i32* %".3"
  %".10" = call i32 (i8*, ...) @"printf"(i8* %".8", i32 %".9")
  ret i32 0
  ; return0;
}

@"printf_fmt_0" = private constant [22 x i8] c"Enter an integer: %d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }