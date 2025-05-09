; ModuleID = "./test_files/parser_tests/test.c"
target triple = "arm64-apple-darwin24.4.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca i32, align 4
  ; inta=1;
  store i32 1, i32* %".2", align 4
  %".5" = alloca [1 x i32*], align 8
  ; int*c[1]={&a};
  %".6" = getelementptr [1 x i32*], [1 x i32*]* %".5", i32 0, i32 0
  store i32* %".2", i32** %".6"
  %".9" = alloca i32**, align 8
  ; int**t=c;
  %".10" = getelementptr [1 x i32*], [1 x i32*]* %".5", i32 0, i32 0
  store i32** %".10", i32*** %".9", align 8
  %".13" = bitcast [3 x i8]* @"printf_fmt_0" to i8*
  ; printf(\"%d\",**t);
  %".14" = load i32**, i32*** %".9"
  %".15" = load i32*, i32** %".14"
  %".16" = load i32, i32* %".15"
  %".17" = call i32 (i8*, ...) @"printf"(i8* %".13", i32 %".16")
  ret i32 0
  ; return0;
}

@"printf_fmt_0" = private constant [3 x i8] c"%d\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }