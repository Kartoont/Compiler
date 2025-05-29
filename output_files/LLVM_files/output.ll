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
  ; inttoSkip=8;
  store i32 8, i32* %".2", align 4
  %".5" = load i32, i32* %".2"
  ; reverseCountWithConst(toSkip);
  call void @"reverseCountWithConst"(i32 %".5")
  store i32 3, i32* %".2"
  ; toSkip=3;
  %".10" = load i32, i32* %".2"
  ; reverseCountWithConst(toSkip);
  call void @"reverseCountWithConst"(i32 %".10")
  ret i32 0
  ; return0;
}
define dso_local void @"reverseCountWithConst"(i32 %"toSkip")
{
entry:
  %"toSkip.1" = alloca i32, align 4
  store i32 %"toSkip", i32* %"toSkip.1"
  %".4" = alloca i32, align 4
  store i32 10, i32* %".4", align 4
  br label %"0_while_cond"
"0_while_cond":
  %".7" = load i32, i32* %".4"
  %".8" = icmp sge i32 %".7", 1
  %".9" = zext i1 %".8" to i32
  %".10" = icmp ne i32 %".9", 0
  br i1 %".10", label %"1_while_body", label %"2_while_end"
"1_while_body":
  %".12" = load i32, i32* %".4"
  %".13" = load i32, i32* %"toSkip.1"
  %".14" = icmp ne i32 %".12", %".13"
  %".15" = zext i1 %".14" to i32
  %".16" = icmp ne i32 %".15", 0
  br i1 %".16", label %"3", label %"4"
"2_while_end":
  ret void
"3":
  %".18" = bitcast [4 x i8]* @"printf_fmt_5" to i8*
  %".19" = load i32, i32* %".4"
  %".20" = call i32 (i8*, ...) @"printf"(i8* %".18", i32 %".19")
  br label %"4"
"4":
  %".22" = load i32, i32* %".4"
  %".23" = sub i32 %".22", 1
  store i32 %".23", i32* %".4"
  br label %"0_while_cond"
}
@"printf_fmt_5" = private constant [4 x i8] c"%d\0a\00"

!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }