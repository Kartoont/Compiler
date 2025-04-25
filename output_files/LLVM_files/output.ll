; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; intx=2;
  %".3" = alloca i32, align 4
  store i32 2, i32* %".3", align 4
  ; switch(x){case1:printf(\"x is 1\n\");break;case2:printf(\"x is 2\n\");break;case3:printf(\"x is 3\n\");break;default:printf(\"x is not 1, 2, or 3\n\");}
  %".6" = load i32, i32* %".3"
  %".7" = icmp eq i32 %".6", 1
  %".8" = zext i1 %".7" to i32
  %".9" = icmp ne i32 %".8", 0
  br i1 %".9", label %"0", label %"1"
"0":
  %".11" = bitcast [8 x i8]* @"printf_fmt_2" to i8*
  %".12" = call i32 (i8*, ...) @"printf"(i8* %".11")
  %".13" = bitcast [8 x i8]* @"printf_fmt_3" to i8*
  %".14" = call i32 (i8*, ...) @"printf"(i8* %".13")
  %".15" = bitcast [8 x i8]* @"printf_fmt_4" to i8*
  %".16" = call i32 (i8*, ...) @"printf"(i8* %".15")
  %".17" = bitcast [21 x i8]* @"printf_fmt_5" to i8*
  %".18" = call i32 (i8*, ...) @"printf"(i8* %".17")
  br label %"1"
"1":
  ret i32 0
}

@"printf_fmt_2" = global [8 x i8] c"x is 1\0a\00"
@"printf_fmt_3" = global [8 x i8] c"x is 2\0a\00"
@"printf_fmt_4" = global [8 x i8] c"x is 3\0a\00"
@"printf_fmt_5" = global [21 x i8] c"x is not 1, 2, or 3\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }