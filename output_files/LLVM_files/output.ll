; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca i32, align 4
  store i32 6, i32* %".2", align 4
  %".4" = alloca i32, align 4
  store i32 7, i32* %".4", align 4
  %".6" = bitcast [20 x i8]* @"printf_fmt_0" to i8*
  %".7" = load i32, i32* %".2"
  %".8" = load i32, i32* %".4"
  %".9" = call i32 (i8*, ...) @"printf"(i8* %".6", i32 %".7", i32 %".8")
  store i32 10, i32* %".2"
  store i32 20, i32* %".4"
  %".12" = bitcast [20 x i8]* @"printf_fmt_1" to i8*
  %".13" = load i32, i32* %".2"
  %".14" = load i32, i32* %".4"
  %".15" = call i32 (i8*, ...) @"printf"(i8* %".12", i32 %".13", i32 %".14")
  %".16" = alloca i32*, align 8
  store i32* %".2", i32** %".16"
  %".18" = load i32*, i32** %".16"
  store i32 6, i32* %".18"
  %".20" = bitcast [20 x i8]* @"printf_fmt_2" to i8*
  %".21" = load i32*, i32** %".16"
  %".22" = load i32, i32* %".21"
  %".23" = load i32*, i32** %".16"
  %".24" = getelementptr i32, i32* %".23", i32 1
  %".25" = load i32, i32* %".24"
  %".26" = call i32 (i8*, ...) @"printf"(i8* %".20", i32 %".22", i32 %".25")
  ret i32 0
}

@"printf_fmt_0" = private constant [20 x i8] c"Point p1: (%d, %d)\0a\00"
@"printf_fmt_1" = private constant [20 x i8] c"Point p1: (%d, %d)\0a\00"
@"printf_fmt_2" = private constant [20 x i8] c"Point p2: (%d, %d)\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }