; ModuleID = "test_files/parser_tests/define_tests/multiple_different_type_test.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; #define VERSION 1.0
  ; #define AUTHOR Student
  ; #define DEBUG 1
  ; #define MAX_SIZE 100
  ; printf(\"Program %s by %s\n\",VERSION,AUTHOR);
  %".7" = bitcast [18 x i8]* @"printf_fmt_0" to i8*
  %".8" = bitcast [4 x i8]* @".str.0" to i8*
  %".9" = bitcast [8 x i8]* @".str.1" to i8*
  %".10" = call i32 (i8*, ...) @"printf"(i8* %".7", i8* %".8", i8* %".9")
  ; intarray[MAX_SIZE];
  %".12" = alloca [100 x i32], align 4
  ; printf(\"Array size: %d\n\",MAX_SIZE);
  %".14" = bitcast [16 x i8]* @"printf_fmt_1" to i8*
  %".15" = call i32 (i8*, ...) @"printf"(i8* %".14", i32 100)
  ; if(DEBUG){printf(\"Debug mode enabled\n\");}
  %".17" = icmp ne i32 1, 0
  br i1 %".17", label %"2", label %"3"
"2":
  %".19" = bitcast [20 x i8]* @"printf_fmt_4" to i8*
  %".20" = call i32 (i8*, ...) @"printf"(i8* %".19")
  br label %"3"
"3":
  ret i32 0
}

@"__MACRO_VERSION" = private constant float 0x3ff0000000000000
@"__MACRO_DEBUG" = private constant i32 1
@"__MACRO_MAX_SIZE" = private constant i32 100
@"printf_fmt_0" = global [18 x i8] c"Program %s by %s\0a\00"
@".str.0" = private constant [4 x i8] c"1.0\00"
@".str.1" = private constant [8 x i8] c"Student\00"
@"printf_fmt_1" = global [16 x i8] c"Array size: %d\0a\00"
@"printf_fmt_4" = global [20 x i8] c"Debug mode enabled\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!macro.AUTHOR = !{ !6 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }
!6 = !{ !"Student" }