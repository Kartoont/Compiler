; ModuleID = "test_files/parser_tests/define_tests/basic_expr_test.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; #define PI 3
  ; intradius=21;
  %".4" = alloca i32, align 4
  store i32 21, i32* %".4", align 4
  ; intarea;
  %".7" = alloca i32, align 4
  ; area=PI*radius*radius;
  %".9" = load i32, i32* %".4"
  %".10" = mul i32 3, %".9"
  %".11" = load i32, i32* %".4"
  %".12" = mul i32 %".10", %".11"
  store i32 %".12", i32* %".7"
  ; printf(\"Area of Circle of radius %d: %d\",radius,area);
  %".15" = bitcast [32 x i8]* @"printf_fmt_0" to i8*
  %".16" = load i32, i32* %".4"
  %".17" = load i32, i32* %".7"
  %".18" = call i32 (i8*, ...) @"printf"(i8* %".15", i32 %".16", i32 %".17")
  ret i32 0
}

@"__MACRO_PI" = private constant i32 3
@"printf_fmt_0" = global [32 x i8] c"Area of Circle of radius %d: %d\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }