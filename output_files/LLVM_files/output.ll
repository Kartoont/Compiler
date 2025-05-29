; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)
declare i32 @puts(i8*)

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca float, align 4
  ; floatinput;
  %".4" = bitcast [32 x i8]* @"printf_fmt_0" to i8*
  ; printf(\"Enter a floating-point number: \");
  %".5" = call i32 (i8*, ...) @"printf"(i8* %".4")
  %".7" = bitcast [3 x i8]* @"scanf_fmt_1" to i8*
  ; scanf(\"%f\",&input);
  %".8" = call i32 (i8*, ...) @"scanf"(i8* %".7", float* %".2")
  %".10" = bitcast [17 x i8]* @"printf_fmt_2" to i8*
  ; printf(\"You entered: %f\n\",input);
  %".11" = load float, float* %".2"
  %".12" = fpext float %".11" to double
  %".13" = call i32 (i8*, ...) @"printf"(i8* %".10", double %".12")
  %".15" = load float, float* %".2"
  %".16" = fcmp ogt float %".15",              0x0
  %".17" = zext i1 %".16" to i32
  %".18" = icmp ne i32 %".17", 0
  br i1 %".18", label %"3", label %"5"
"3":
  %".20" = bitcast [25 x i8]* @"printf_fmt_6" to i8*
  %".21" = call i32 (i8*, ...) @"printf"(i8* %".20")
  br label %"4"
"4":
  ret i32 0
  ; return0;
"5":
  %".23" = load float, float* %".2"
  %".24" = fcmp olt float %".23",              0x0
  %".25" = zext i1 %".24" to i32
  %".26" = icmp ne i32 %".25", 0
  br i1 %".26", label %"7", label %"8"
"7":
  %".28" = bitcast [25 x i8]* @"printf_fmt_9" to i8*
  %".29" = call i32 (i8*, ...) @"printf"(i8* %".28")
  br label %"4"
"8":
  %".31" = bitcast [21 x i8]* @"printf_fmt_10" to i8*
  %".32" = call i32 (i8*, ...) @"printf"(i8* %".31")
  br label %"4"
}

@"printf_fmt_0" = private constant [32 x i8] c"Enter a floating-point number: \00"
@"scanf_fmt_1" = global [3 x i8] c"%f\00"
@"printf_fmt_2" = private constant [17 x i8] c"You entered: %f\0a\00"
@"printf_fmt_6" = private constant [25 x i8] c"The number is positive.\0a\00"
@"printf_fmt_9" = private constant [25 x i8] c"The number is negative.\0a\00"
@"printf_fmt_10" = private constant [21 x i8] c"The number is zero.\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }