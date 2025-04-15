; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; #define false 0
  ; #define true 1
  ; #define bool int
  ; boolval=false;
  %".6" = alloca i32, align 4
  store i32 0, i32* %".6", align 4
  ; boolsome_value=true;
  %".9" = alloca i32, align 4
  store i32 1, i32* %".9", align 4
  ; intbool=5;
  %".12" = alloca i32, align 4
  store i32 5, i32* %".12", align 4
  ; printf(\"%d\n\",val);
  %".15" = bitcast [4 x i8]* @"printf_fmt_0" to i8*
  %".16" = load i32, i32* %".6"
  %".17" = call i32 (i8*, ...) @"printf"(i8* %".15", i32 %".16")
  ; printf(\"%d\n\",some_value);
  %".19" = bitcast [4 x i8]* @"printf_fmt_1" to i8*
  %".20" = load i32, i32* %".9"
  %".21" = call i32 (i8*, ...) @"printf"(i8* %".19", i32 %".20")
  ret i32 0
}

@"__MACRO_false" = private constant i32 0
@"__MACRO_true" = private constant i32 1
@"printf_fmt_0" = global [4 x i8] c"%d\0a\00"
@"printf_fmt_1" = global [4 x i8] c"%d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!macro.bool = !{ !6 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }
!6 = !{ !"#define bool int" }