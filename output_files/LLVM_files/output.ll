; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; #define bool int
  ; #define false 0
  ; #define true 1
  ; boolval=false;
  %".6" = alloca i1, align 1
  %".7" = icmp ne i32 0, 0
  store i1 %".7", i1* %".6", align 1
  ; boolsome_value=true;
  %".10" = alloca i1, align 1
  %".11" = icmp ne i32 1, 0
  store i1 %".11", i1* %".10", align 1
  ; printf(\"%d\n\",val);
  %".14" = bitcast [4 x i8]* @"printf_fmt_0" to i8*
  %".15" = load i1, i1* %".6"
  %".16" = call i32 (i8*, ...) @"printf"(i8* %".14", i1 %".15")
  ; printf(\"%d\n\",some_value);
  %".18" = bitcast [4 x i8]* @"printf_fmt_1" to i8*
  %".19" = load i1, i1* %".10"
  %".20" = call i32 (i8*, ...) @"printf"(i8* %".18", i1 %".19")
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