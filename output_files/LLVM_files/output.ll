; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

%"struct_Point" = type {float, float}
declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)
declare i32 @puts(i8*)

@"struct_Point" = internal global %"struct_Point" {float              0x0, float              0x0}
define dso_local i32 @"main"()
{
entry:
  %".2" = alloca float, align 4
  ; floatf=5.9;
  store float 0x40179999a0000000, float* %".2", align 4
  %".5" = bitcast [17 x i8]* @"printf_fmt_0" to i8*
  ; printf(\"Float value: %f\n\",f);
  %".6" = load float, float* %".2"
  %".7" = fpext float %".6" to double
  %".8" = call i32 (i8*, ...) @"printf"(i8* %".5", double %".7")
  %".10" = alloca %"struct_Point", align 4
  ; Pointp1;
  %"struct_Point.x" = getelementptr %"struct_Point", %"struct_Point"* %".10", i32 0, i32 0
  ; p1.x=10.0;
  store float 0x4024000000000000, float* %"struct_Point.x"
  %"struct_Point.y" = getelementptr %"struct_Point", %"struct_Point"* %".10", i32 0, i32 1
  ; p1.y=20.0;
  store float 0x4034000000000000, float* %"struct_Point.y"
  %".16" = bitcast [20 x i8]* @"printf_fmt_1" to i8*
  ; printf(\"Point p1: (%f, %f)\n\",p1.x,p1.y);
  %"struct_Point.x.1" = getelementptr %"struct_Point", %"struct_Point"* %".10", i32 0, i32 0
  %"struct_Point.y.1" = getelementptr %"struct_Point", %"struct_Point"* %".10", i32 0, i32 1
  %".17" = call i32 (i8*, ...) @"printf"(i8* %".16", float* %"struct_Point.x.1", float* %"struct_Point.y.1")
  %".19" = alloca %"struct_Point"*, align 8
  ; Point*p2;
  store %"struct_Point"* %".10", %"struct_Point"** %".19"
  ; p2=&p1;
  %".23" = load %"struct_Point"*, %"struct_Point"** %".19"
  ; p2->x=30.0;
  %"p2->x" = getelementptr %"struct_Point", %"struct_Point"* %".23", i32 0, i32 0
  store float 0x403e000000000000, float* %"p2->x"
  %".26" = load %"struct_Point"*, %"struct_Point"** %".19"
  ; p2->y=40.0;
  %"p2->y" = getelementptr %"struct_Point", %"struct_Point"* %".26", i32 0, i32 1
  store float 0x4044000000000000, float* %"p2->y"
  %".29" = bitcast [20 x i8]* @"printf_fmt_2" to i8*
  ; printf(\"Point p2: (%f, %f)\n\",p2->x,p2->y);
  %".30" = load %"struct_Point"*, %"struct_Point"** %".19"
  %"p2->x.1" = getelementptr %"struct_Point", %"struct_Point"* %".30", i32 0, i32 0
  %".31" = load %"struct_Point"*, %"struct_Point"** %".19"
  %"p2->y.1" = getelementptr %"struct_Point", %"struct_Point"* %".31", i32 0, i32 1
  %".32" = call i32 (i8*, ...) @"printf"(i8* %".29", float* %"p2->x.1", float* %"p2->y.1")
  %".34" = bitcast [42 x i8]* @"printf_fmt_3" to i8*
  ; printf(\"Point p1 after p2 modification: (%f, %f)\n\",p1.x,p1.y);
  %"struct_Point.x.2" = getelementptr %"struct_Point", %"struct_Point"* %".10", i32 0, i32 0
  %"struct_Point.y.2" = getelementptr %"struct_Point", %"struct_Point"* %".10", i32 0, i32 1
  %".35" = call i32 (i8*, ...) @"printf"(i8* %".34", float* %"struct_Point.x.2", float* %"struct_Point.y.2")
  ret i32 0
  ; return0;
}

@"printf_fmt_0" = private constant [17 x i8] c"Float value: %f\0a\00"
@"printf_fmt_1" = private constant [20 x i8] c"Point p1: (%f, %f)\0a\00"
@"printf_fmt_2" = private constant [20 x i8] c"Point p2: (%f, %f)\0a\00"
@"printf_fmt_3" = private constant [42 x i8] c"Point p1 after p2 modification: (%f, %f)\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }