; ModuleID = "./test_files/parser_tests/test.c"
target triple = "arm64-apple-darwin24.4.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"printthings"(i8* %"z")
{
entry:
  %"z.1" = alloca i8*, align 8
  store i8* %"z", i8** %"z.1"
  %".4" = bitcast [3 x i8]* @"printf_fmt_0" to i8*
  %".5" = load i8*, i8** %"z.1"
  %".6" = call i32 (i8*, ...) @"printf"(i8* %".4", i8* %".5")
  ret i32 5
}

@"printf_fmt_0" = private constant [3 x i8] c"%s\00"
define dso_local i32 @"main"()
{
entry:
  %".2" = bitcast [6 x i8]* @"str_0" to i8*
  ; printthings(\"jajaj\");
  %".3" = call i32 @"printthings"(i8* %".2")
  ret i32 0
  ; return0;
}

@"str_0" = private constant [6 x i8] c"jajaj\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }