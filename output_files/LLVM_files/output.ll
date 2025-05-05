; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

@"struct_Point" = internal global {i32, i32} {i32 0, i32 0}
define dso_local i32 @"main"()
{
entry:
  %".2" = alloca {i32, i32}, align 4
  %"p1.x" = getelementptr {i32, i32}, {i32, i32}* %".2", i32 0, i32 0
  %"p1.x.load" = load i32, i32* %"p1.x"
  store i32 10, i32* %"p1.x"
  %"p1.y" = getelementptr {i32, i32}, {i32, i32}* %".2", i32 0, i32 1
  %"p1.y.load" = load i32, i32* %"p1.y"
  store i32 20, i32* %"p1.y"
  %".5" = bitcast [20 x i8]* @"printf_fmt_0" to i8*
  %"p1.x.1" = getelementptr {i32, i32}, {i32, i32}* %".2", i32 0, i32 0
  %"p1.x.load.1" = load i32, i32* %"p1.x.1"
  %".6" = load i32, i32* %"p1.x.1"
  %"p1.y.1" = getelementptr {i32, i32}, {i32, i32}* %".2", i32 0, i32 1
  %"p1.y.load.1" = load i32, i32* %"p1.y.1"
  %".7" = load i32, i32* %"p1.y.1"
  %".8" = call i32 (i8*, ...) @"printf"(i8* %".5", i32 %".6", i32 %".7")
  %".9" = alloca {i32, i32}*, align 8
  store {i32, i32}* %".2", {i32, i32}** %".9"
  %".11" = load {i32, i32}*, {i32, i32}** %".9"
  %"p2->x" = getelementptr {i32, i32}, {i32, i32}* %".11", i32 0, i32 0
  store i32 30, i32* %"p2->x"
  %".13" = load {i32, i32}*, {i32, i32}** %".9"
  %"p2->y" = getelementptr {i32, i32}, {i32, i32}* %".13", i32 0, i32 1
  store i32 40, i32* %"p2->y"
  %".15" = bitcast [20 x i8]* @"printf_fmt_1" to i8*
  %".16" = load {i32, i32}*, {i32, i32}** %".9"
  %"p2->x.1" = getelementptr {i32, i32}, {i32, i32}* %".16", i32 0, i32 0
  %".17" = load i32, i32* %"p2->x.1"
  %".18" = load {i32, i32}*, {i32, i32}** %".9"
  %"p2->y.1" = getelementptr {i32, i32}, {i32, i32}* %".18", i32 0, i32 1
  %".19" = load i32, i32* %"p2->y.1"
  %".20" = call i32 (i8*, ...) @"printf"(i8* %".15", i32 %".17", i32 %".19")
  %".21" = bitcast [42 x i8]* @"printf_fmt_2" to i8*
  %"p1.x.2" = getelementptr {i32, i32}, {i32, i32}* %".2", i32 0, i32 0
  %"p1.x.load.2" = load i32, i32* %"p1.x.2"
  %".22" = load i32, i32* %"p1.x.2"
  %"p1.y.2" = getelementptr {i32, i32}, {i32, i32}* %".2", i32 0, i32 1
  %"p1.y.load.2" = load i32, i32* %"p1.y.2"
  %".23" = load i32, i32* %"p1.y.2"
  %".24" = call i32 (i8*, ...) @"printf"(i8* %".21", i32 %".22", i32 %".23")
  ret i32 0
}

@"printf_fmt_0" = private constant [20 x i8] c"Point p1: (%d, %d)\0a\00"
@"printf_fmt_1" = private constant [20 x i8] c"Point p2: (%d, %d)\0a\00"
@"printf_fmt_2" = private constant [42 x i8] c"Point p1 after p2 modification: (%d, %d)\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }