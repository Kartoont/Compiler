; ModuleID = "test_files/parser_tests/test_set_1/test_file_10.c"
target triple = "arm64-apple-darwin24.4.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca i32, align 4
  %".3" = sub i32 0, 55
  store i32 %".3", i32* %".2", align 4
  %".5" = load i32, i32* %".2"
  %".6" = add i32 %".5", 1
  store i32 %".6", i32* %".2"
  %".8" = load i32, i32* %".2"
  %".9" = add i32 %".8", 1
  store i32 %".9", i32* %".2"
  store i32 %".8", i32* %".2"
  %".12" = alloca i32, align 4
  %".13" = load i32, i32* %".2"
  %".14" = add i32 %".13", 1
  store i32 %".14", i32* %".2"
  store i32 %".13", i32* %".12", align 4
  %".17" = load i32, i32* %".12"
  %".18" = load i32, i32* %".12"
  %".19" = add i32 %".18", 1
  store i32 %".19", i32* %".12"
  %".21" = sub i32 %".17", %".18"
  store i32 %".21", i32* %".12"
  %".23" = load i32, i32* %".12"
  %".24" = add i32 %".23", 1
  store i32 %".24", i32* %".12"
  %".26" = bitcast [4 x i8]* @"printf_fmt_0" to i8*
  %".27" = load i32, i32* %".2"
  %".28" = call i32 (i8*, ...) @"printf"(i8* %".26", i32 %".27")
  %".29" = bitcast [4 x i8]* @"printf_fmt_1" to i8*
  %".30" = load i32, i32* %".12"
  %".31" = call i32 (i8*, ...) @"printf"(i8* %".29", i32 %".30")
  ret i32 0
}

@"printf_fmt_0" = private constant [4 x i8] c"%d\0a\00"
@"printf_fmt_1" = private constant [4 x i8] c"%d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }