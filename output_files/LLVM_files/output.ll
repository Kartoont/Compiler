; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

%"struct_Point" = type {i32, i32}
declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)
declare i32 @puts(i8*)

@"struct_Point" = internal global %"struct_Point" {i32 0, i32 0}
define dso_local i32 @"main"()
{
entry:
  %".2" = alloca %"struct_Point", align 4
  ; Pointp1;
  %"struct_Point.x" = getelementptr %"struct_Point", %"struct_Point"* %".2", i32 0, i32 0
  ; p1.x=10;
  store i32 10, i32* %"struct_Point.x"
  %"struct_Point.y" = getelementptr %"struct_Point", %"struct_Point"* %".2", i32 0, i32 1
  ; p1.y=20;
  store i32 20, i32* %"struct_Point.y"
  %".8" = bitcast [20 x i8]* @"printf_fmt_0" to i8*
  ; printf(\"Point p1: (%d, %d)\n\",p1.x,p1.y);
  %"struct_Point.x.1" = getelementptr %"struct_Point", %"struct_Point"* %".2", i32 0, i32 0
  %".9" = load i32, i32* %"struct_Point.x.1"
  %"struct_Point.y.1" = getelementptr %"struct_Point", %"struct_Point"* %".2", i32 0, i32 1
  %".10" = load i32, i32* %"struct_Point.y.1"
  %".11" = call i32 (i8*, ...) @"printf"(i8* %".8", i32 %".9", i32 %".10")
  %".13" = alloca %"struct_Point"*, align 8
  ; Point*p2;
  store %"struct_Point"* %".2", %"struct_Point"** %".13"
  ; p2=&p1;
  %".17" = load %"struct_Point"*, %"struct_Point"** %".13"
  ; p2->x=30;
  %"p2->x" = getelementptr %"struct_Point", %"struct_Point"* %".17", i32 0, i32 0
  store i32 30, i32* %"p2->x"
  %".20" = load %"struct_Point"*, %"struct_Point"** %".13"
  ; p2->y=40;
  %"p2->y" = getelementptr %"struct_Point", %"struct_Point"* %".20", i32 0, i32 1
  store i32 40, i32* %"p2->y"
  %".23" = bitcast [20 x i8]* @"printf_fmt_1" to i8*
  ; printf(\"Point p2: (%d, %d)\n\",p2->x,p2->y);
  %".24" = load %"struct_Point"*, %"struct_Point"** %".13"
  %"p2->x.1" = getelementptr %"struct_Point", %"struct_Point"* %".24", i32 0, i32 0
  %".25" = load i32, i32* %"p2->x.1"
  %".26" = load %"struct_Point"*, %"struct_Point"** %".13"
  %"p2->y.1" = getelementptr %"struct_Point", %"struct_Point"* %".26", i32 0, i32 1
  %".27" = load i32, i32* %"p2->y.1"
  %".28" = call i32 (i8*, ...) @"printf"(i8* %".23", i32 %".25", i32 %".27")
  %".30" = bitcast [42 x i8]* @"printf_fmt_2" to i8*
  ; printf(\"Point p1 after p2 modification: (%d, %d)\n\",p1.x,p1.y);
  %"struct_Point.x.2" = getelementptr %"struct_Point", %"struct_Point"* %".2", i32 0, i32 0
  %".31" = load i32, i32* %"struct_Point.x.2"
  %"struct_Point.y.2" = getelementptr %"struct_Point", %"struct_Point"* %".2", i32 0, i32 1
  %".32" = load i32, i32* %"struct_Point.y.2"
  %".33" = call i32 (i8*, ...) @"printf"(i8* %".30", i32 %".31", i32 %".32")
  ret i32 0
  ; return0;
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