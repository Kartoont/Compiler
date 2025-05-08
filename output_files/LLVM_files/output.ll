; ModuleID = "./test_files/parser_tests/test.c"
target triple = "arm64-apple-darwin24.4.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

@"x" = internal global i32 5
@"y" = internal global [4 x i32] [i32 1, i32 2, i32 3, i32 4]
define dso_local i32 @"main"()
{
entry:
  %".2" = alloca [3 x i32], align 4
  ; intarr[]={10,20,30};
  %".3" = alloca [3 x i32]
  store [3 x i32] [i32 10, i32 20, i32 30], [3 x i32]* %".3"
  %".5" = bitcast [3 x i32]* %".2" to i8*
  %".6" = bitcast [3 x i32]* %".3" to i8*
  call void @"llvm.memcpy.p0i8.p0i8.i64"(i8* %".5", i8* %".6", i64 12, i1 1)
  store [3 x i32] [i32 10, i32 20, i32 30], [3 x i32]* %".2", align 4
  %".10" = alloca i32*, align 8
  ; int*p=arr[1];
  %".11" = getelementptr [3 x i32], [3 x i32]* %".2", i32 0, i32 1
  store i32* %".11", i32** %".10", align 8
  %".14" = bitcast [20 x i8]* @"printf_fmt_0" to i8*
  ; printf(\"Eerste element: %d\n\",p);
  %".15" = load i32*, i32** %".10"
  %".16" = load i32, i32* %".15"
  %".17" = call i32 (i8*, ...) @"printf"(i8* %".14", i32 %".16")
  ret i32 0
  ; return0;
}

declare void @"llvm.memcpy.p0i8.p0i8.i64"(i8* %".1", i8* %".2", i64 %".3", i1 %".4")

@"printf_fmt_0" = private constant [20 x i8] c"Eerste element: %d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }