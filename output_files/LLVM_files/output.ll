; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)
declare i32 @puts(i8*)

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca i32, align 4
  ; inti;
  br label %"0_while_cond"
"0_while_cond":
  %".5" = load i32, i32* %".2"
  %".6" = icmp slt i32 %".5", 1
  %".7" = zext i1 %".6" to i32
  %".8" = icmp ne i32 %".7", 0
  br i1 %".8", label %"1_while_body", label %"2_while_end"
"1_while_body":
  %".10" = bitcast [24 x i8]* @"printf_fmt_3" to i8*
  %".11" = call i32 (i8*, ...) @"printf"(i8* %".10")
  %".12" = load i32, i32* %".2"
  %".13" = add i32 %".12", 1
  store i32 %".13", i32* %".2"
  br label %"0_while_cond"
"2_while_end":
  store i32 0, i32* %".2"
  br label %"4_while_cond"
"4_while_cond":
  %".18" = load i32, i32* %".2"
  %".19" = icmp slt i32 %".18", 10
  %".20" = zext i1 %".19" to i32
  %".21" = icmp ne i32 %".20", 0
  br i1 %".21", label %"5_while_body", label %"6_while_end"
"5_while_body":
  %".23" = load i32, i32* %".2"
  %".24" = icmp eq i32 %".23", 4
  %".25" = zext i1 %".24" to i32
  %".26" = icmp ne i32 %".25", 0
  br i1 %".26", label %"8", label %"9"
"6_while_end":
  ret i32 0
  ; return0;
"7_for_inc":
  %".34" = load i32, i32* %".2"
  %".35" = add i32 %".34", 1
  store i32 %".35", i32* %".2"
  br label %"4_while_cond"
"8":
  br label %"7_for_inc"
"9":
  %".30" = bitcast [4 x i8]* @"printf_fmt_11" to i8*
  %".31" = load i32, i32* %".2"
  %".32" = call i32 (i8*, ...) @"printf"(i8* %".30", i32 %".31")
  br label %"7_for_inc"
"10.dead_after_continue":
  unreachable
}

@"printf_fmt_3" = private constant [24 x i8] c"This should print once\0a\00"
@"printf_fmt_11" = private constant [4 x i8] c"%d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }