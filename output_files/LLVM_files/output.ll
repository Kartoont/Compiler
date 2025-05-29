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
  %".2" = alloca %"struct_Point", align 4
  ; structPointp1;
  %"struct_Point.x" = getelementptr %"struct_Point", %"struct_Point"* %".2", i32 0, i32 0
  ; p1.x=10.0;
  store float 0x4024000000000000, float* %"struct_Point.x"
  %"struct_Point.y" = getelementptr %"struct_Point", %"struct_Point"* %".2", i32 0, i32 1
  ; p1.y=20.0;
  store float 0x4034000000000000, float* %"struct_Point.y"
  %".8" = bitcast [20 x i8]* @"printf_fmt_0" to i8*
  ; printf(\"Point p1: (%f, %f)\n\",p1.x,p1.y);
  %"struct_Point.x.1" = getelementptr %"struct_Point", %"struct_Point"* %".2", i32 0, i32 0
  %".9" = load float, float* %"struct_Point.x.1"
  %".10" = fpext float %".9" to double
  %"struct_Point.y.1" = getelementptr %"struct_Point", %"struct_Point"* %".2", i32 0, i32 1
  %".11" = load float, float* %"struct_Point.y.1"
  %".12" = fpext float %".11" to double
  %".13" = call i32 (i8*, ...) @"printf"(i8* %".8", double %".10", double %".12")
  %".15" = alloca %"struct_Point"*, align 8
  ; structPoint*p2;
  store %"struct_Point"* %".2", %"struct_Point"** %".15"
  ; p2=&p1;
  %".19" = load %"struct_Point"*, %"struct_Point"** %".15"
  ; p2->x=30.0;
  %"p2->x" = getelementptr %"struct_Point", %"struct_Point"* %".19", i32 0, i32 0
  store float 0x403e000000000000, float* %"p2->x"
  %".22" = load %"struct_Point"*, %"struct_Point"** %".15"
  ; p2->y=40.0;
  %"p2->y" = getelementptr %"struct_Point", %"struct_Point"* %".22", i32 0, i32 1
  store float 0x4044000000000000, float* %"p2->y"
  %".25" = bitcast [20 x i8]* @"printf_fmt_1" to i8*
  ; printf(\"Point p2: (%f, %f)\n\",p2->x,p2->y);
  %".26" = load %"struct_Point"*, %"struct_Point"** %".15"
  %"p2->x.1" = getelementptr %"struct_Point", %"struct_Point"* %".26", i32 0, i32 0
  %".27" = load float, float* %"p2->x.1"
  %".28" = fpext float %".27" to double
  %".29" = load %"struct_Point"*, %"struct_Point"** %".15"
  %"p2->y.1" = getelementptr %"struct_Point", %"struct_Point"* %".29", i32 0, i32 1
  %".30" = load float, float* %"p2->y.1"
  %".31" = fpext float %".30" to double
  %".32" = call i32 (i8*, ...) @"printf"(i8* %".25", double %".28", double %".31")
  %".34" = bitcast [42 x i8]* @"printf_fmt_2" to i8*
  ; printf(\"Point p1 after p2 modification: (%f, %f)\n\",p1.x,p1.y);
  %"struct_Point.x.2" = getelementptr %"struct_Point", %"struct_Point"* %".2", i32 0, i32 0
  %".35" = load float, float* %"struct_Point.x.2"
  %".36" = fpext float %".35" to double
  %"struct_Point.y.2" = getelementptr %"struct_Point", %"struct_Point"* %".2", i32 0, i32 1
  %".37" = load float, float* %"struct_Point.y.2"
  %".38" = fpext float %".37" to double
  %".39" = call i32 (i8*, ...) @"printf"(i8* %".34", double %".36", double %".38")
  ret i32 0
  ; return0;
}

@"printf_fmt_0" = private constant [20 x i8] c"Point p1: (%f, %f)\0a\00"
@"printf_fmt_1" = private constant [20 x i8] c"Point p2: (%f, %f)\0a\00"
@"printf_fmt_2" = private constant [42 x i8] c"Point p1 after p2 modification: (%f, %f)\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }