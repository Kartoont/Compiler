; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; inti;
  %".3" = alloca i32, align 4
  ; printf(\"Enter a number: \");
  %".5" = bitcast [17 x i8]* @"printf_fmt_0" to i8*
  %".6" = call i32 (i8*, ...) @"printf"(i8* %".5")
  ; scanf(\"%d\",&i);
  %".8" = bitcast [3 x i8]* @"scanf_fmt_1" to i8*
  %".9" = call i32 (i8*, ...) @"scanf"(i8* %".8", i32* %".3")
  ; printf(\"You entered: %d\n\",i);
  %".11" = bitcast [17 x i8]* @"printf_fmt_2" to i8*
  %".12" = load i32, i32* %".3"
  %".13" = call i32 (i8*, ...) @"printf"(i8* %".11", i32 %".12")
  ret i32 0
}

@"printf_fmt_0" = global [17 x i8] c"Enter a number: \00"
@"scanf_fmt_1" = global [3 x i8] c"%d\00"
@"printf_fmt_2" = global [17 x i8] c"You entered: %d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }