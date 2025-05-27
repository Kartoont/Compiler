; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"factorial"(i32 %"n")
{
entry:
  %"n.1" = alloca i32, align 4
  store i32 %"n", i32* %"n.1"
  %".4" = load i32, i32* %"n.1"
  %".5" = icmp sle i32 %".4", 1
  %".6" = zext i1 %".5" to i32
  %".7" = icmp ne i32 %".6", 0
  br i1 %".7", label %"0", label %"1"
"0":
  ret i32 1
"1":
  %".10" = load i32, i32* %"n.1"
  %".11" = load i32, i32* %"n.1"
  %".12" = sub i32 %".11", 1
  %".13" = call i32 @"factorial"(i32 %".12")
  %".14" = mul i32 %".10", %".13"
  ret i32 %".14"
}

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca i32, align 4
  ; inta=5;
  store i32 5, i32* %".2", align 4
  %".5" = bitcast [9 x i8]* @"printf_fmt_2" to i8*
  ; printf(\"5! = %d\n\",factorial(a));
  %".6" = load i32, i32* %".2"
  %".7" = call i32 @"factorial"(i32 %".6")
  %".8" = call i32 (i8*, ...) @"printf"(i8* %".5", i32 %".7")
  ret i32 0
  ; return0;
}

@"printf_fmt_2" = private constant [9 x i8] c"5! = %d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }