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
  ; intx=2;
  store i32 2, i32* %".2", align 4
  %".5" = load i32, i32* %".2"
  %".6" = icmp eq i32 %".5", 1
  %".7" = zext i1 %".6" to i32
  %".8" = icmp ne i32 %".7", 0
  br i1 %".8", label %"0", label %"2"
"0":
  %".10" = bitcast [8 x i8]* @"printf_fmt_3" to i8*
  %".11" = call i32 (i8*, ...) @"printf"(i8* %".10")
  br label %"1"
"1":
  ret i32 0
  ; return0;
"2":
  %".13" = load i32, i32* %".2"
  %".14" = icmp eq i32 %".13", 2
  %".15" = zext i1 %".14" to i32
  %".16" = icmp ne i32 %".15", 0
  br i1 %".16", label %"4", label %"5"
"4":
  %".18" = bitcast [8 x i8]* @"printf_fmt_6" to i8*
  %".19" = call i32 (i8*, ...) @"printf"(i8* %".18")
  br label %"1"
"5":
  %".21" = load i32, i32* %".2"
  %".22" = icmp eq i32 %".21", 3
  %".23" = zext i1 %".22" to i32
  %".24" = icmp ne i32 %".23", 0
  br i1 %".24", label %"7", label %"8"
"7":
  %".26" = bitcast [8 x i8]* @"printf_fmt_9" to i8*
  %".27" = call i32 (i8*, ...) @"printf"(i8* %".26")
  br label %"1"
"8":
  %".29" = bitcast [21 x i8]* @"printf_fmt_10" to i8*
  %".30" = call i32 (i8*, ...) @"printf"(i8* %".29")
  br label %"1"
}

@"printf_fmt_3" = private constant [8 x i8] c"x is 1\0a\00"
@"printf_fmt_6" = private constant [8 x i8] c"x is 2\0a\00"
@"printf_fmt_9" = private constant [8 x i8] c"x is 3\0a\00"
@"printf_fmt_10" = private constant [21 x i8] c"x is not 1, 2, or 3\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }