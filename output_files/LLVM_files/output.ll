; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; intx=1;
  %".3" = alloca i32, align 4
  store i32 1, i32* %".3", align 4
  ; switch(x){case1:printf(\"x is 1\n\");// Intentional fall-throughcase2:printf(\"x is 1 or 2\n\");break;case3:case4:printf(\"x is 3 or 4\n\");break;}
  %".6" = load i32, i32* %".3"
  %".7" = icmp eq i32 %".6", 1
  %".8" = zext i1 %".7" to i32
  %".9" = icmp ne i32 %".8", 0
  br i1 %".9", label %"0", label %"2"
"0":
  %".11" = bitcast [8 x i8]* @"printf_fmt_3" to i8*
  %".12" = call i32 (i8*, ...) @"printf"(i8* %".11")
  %".13" = bitcast [13 x i8]* @"printf_fmt_4" to i8*
  %".14" = call i32 (i8*, ...) @"printf"(i8* %".13")
  br label %"1"
"1":
  ret i32 0
"2":
  %".16" = load i32, i32* %".3"
  %".17" = icmp eq i32 %".16", 2
  %".18" = zext i1 %".17" to i32
  %".19" = icmp ne i32 %".18", 0
  br i1 %".19", label %"5", label %"6"
"5":
  %".21" = bitcast [13 x i8]* @"printf_fmt_7" to i8*
  %".22" = call i32 (i8*, ...) @"printf"(i8* %".21")
  br label %"1"
"6":
  %".24" = load i32, i32* %".3"
  %".25" = icmp eq i32 %".24", 3
  %".26" = zext i1 %".25" to i32
  %".27" = icmp ne i32 %".26", 0
  br i1 %".27", label %"8", label %"9"
"8":
  %".29" = bitcast [13 x i8]* @"printf_fmt_10" to i8*
  %".30" = call i32 (i8*, ...) @"printf"(i8* %".29")
  br label %"1"
"9":
  %".32" = load i32, i32* %".3"
  %".33" = icmp eq i32 %".32", 4
  %".34" = zext i1 %".33" to i32
  %".35" = icmp ne i32 %".34", 0
  br i1 %".35", label %"11", label %"1"
"11":
  %".37" = bitcast [13 x i8]* @"printf_fmt_12" to i8*
  %".38" = call i32 (i8*, ...) @"printf"(i8* %".37")
  br label %"1"
}

@"printf_fmt_3" = global [8 x i8] c"x is 1\0a\00"
@"printf_fmt_4" = global [13 x i8] c"x is 1 or 2\0a\00"
@"printf_fmt_7" = global [13 x i8] c"x is 1 or 2\0a\00"
@"printf_fmt_10" = global [13 x i8] c"x is 3 or 4\0a\00"
@"printf_fmt_12" = global [13 x i8] c"x is 3 or 4\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }