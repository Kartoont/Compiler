; ModuleID = "./test_files/parser_tests/test.c"
target triple = "arm64-apple-darwin24.3.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; charnumbers[5]={'a','b','c','d','e'};
  %".3" = alloca [5 x i8], align 1
  %".4" = alloca [5 x i8]
  store [5 x i8] [i8 97, i8 98, i8 99, i8 100, i8 101], [5 x i8]* %".4"
  %".6" = bitcast [5 x i8]* %".3" to i8*
  %".7" = bitcast [5 x i8]* %".4" to i8*
  call void @"llvm.memcpy.p0i8.p0i8.i64"(i8* %".6", i8* %".7", i64 5, i1 1)
  store [5 x i8] [i8 97, i8 98, i8 99, i8 100, i8 101], [5 x i8]* %".3", align 1
  ; char*p;
  %".11" = alloca i8*, align 8
  ; p=numbers;
  %".13" = getelementptr [5 x i8], [5 x i8]* %".3", i32 0, i32 0
  store i8* %".13", i8** %".11"
  ; printf(\"p = %c\",*(p++));
  %".16" = bitcast [7 x i8]* @"printf_fmt_0" to i8*
  %".17" = load i8*, i8** %".11"
  %".18" = getelementptr i8, i8* %".17", i32 1
  store i8* %".18", i8** %".11"
  %".20" = load i8, i8* %".17"
  %".21" = call i32 (i8*, ...) @"printf"(i8* %".16", i8 %".20")
  ret i32 0
}

declare void @"llvm.memcpy.p0i8.p0i8.i64"(i8* %".1", i8* %".2", i64 %".3", i1 %".4")

@"printf_fmt_0" = global [7 x i8] c"p = %c\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }