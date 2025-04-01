; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  %".2" = alloca i32, align 4
  store i32 10, i32* %".2", align 4
  %".4" = alloca float, align 4
  store float 0x40091eb860000000, float* %".4", align 4
  %".6" = alloca i8, align 1
  store i8 65, i8* %".6", align 1
  %".8" = alloca i32, align 4
  %".9" = load i32, i32* @"BLUE"
  store i32 %".9", i32* %".8", align 4
  %".11" = alloca i32*, align 8
  %".12" = alloca float*, align 8
  %".13" = alloca i8*, align 8
  %".14" = alloca i32*, align 8
  ; intPtr=&globalInt;
  store i32* %".2", i32** %".11"
  ; floatPtr=&globalFloat;
  store float* %".4", float** %".12"
  ; charPtr=&globalChar;
  store i8* %".6", i8** %".13"
  ; colorPtr=&globalColor;
  store i32* %".8", i32** %".14"
  ; printf(\"Global int value: %d\n\",*intPtr);
  %".24" = bitcast [22 x i8]* @"printf_fmt_0" to i8*
  %".25" = load i32*, i32** %".11"
  %".26" = load i32, i32* %".25"
  %".27" = call i32 (i8*, ...) @"printf"(i8* %".24", i32 %".26")
  ; printf(\"Global float value: %.2f\n\",*floatPtr);
  %".29" = bitcast [26 x i8]* @"printf_fmt_1" to i8*
  %".30" = load float*, float** %".12"
  %".31" = load float, float* %".30"
  %".32" = call i32 (i8*, ...) @"printf"(i8* %".29", float %".31")
  ; printf(\"Global char value: %c\n\",*charPtr);
  %".34" = bitcast [23 x i8]* @"printf_fmt_2" to i8*
  %".35" = load i8*, i8** %".13"
  %".36" = load i8, i8* %".35"
  %".37" = call i32 (i8*, ...) @"printf"(i8* %".34", i8 %".36")
  ; printf(\"Global enum value: %d (BLUE)\n\",*colorPtr);
  %".39" = bitcast [30 x i8]* @"printf_fmt_3" to i8*
  %".40" = load i32*, i32** %".14"
  %".41" = load i32, i32* %".40"
  %".42" = call i32 (i8*, ...) @"printf"(i8* %".39", i32 %".41")
  ret i32 0
}

@"RED" = internal global i32 0
@"GREEN" = internal global i32 1
@"BLUE" = internal global i32 2
@"printf_fmt_0" = global [22 x i8] c"Global int value: %d\0a\00"
@"printf_fmt_1" = global [26 x i8] c"Global float value: %.2f\0a\00"
@"printf_fmt_2" = global [23 x i8] c"Global char value: %c\0a\00"
@"printf_fmt_3" = global [30 x i8] c"Global enum value: %d (BLUE)\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }