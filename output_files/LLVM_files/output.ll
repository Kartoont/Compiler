; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; struct Point {}
  ; inta=5;
  %".4" = alloca i32, align 4
  store i32 5, i32* %".4", align 4
  ; int*p_a;
  %".7" = alloca i32*, align 8
  ; p_a=&a;// Initialize p_a to point to a
  store i32* %".4", i32** %".7"
  ; structPointp1;
  %".11" = alloca {i32, i32}, align 4
  ; p1.x=10;
  %"p1.x" = getelementptr {i32, i32}, {i32, i32}* %".11", i32 0, i32 0
  %"p1.x.load" = load i32, i32* %"p1.x"
  store i32 10, i32* %"p1.x"
  ; p1.y=20;
  %"p1.y" = getelementptr {i32, i32}, {i32, i32}* %".11", i32 0, i32 1
  %"p1.y.load" = load i32, i32* %"p1.y"
  store i32 20, i32* %"p1.y"
  ; printf(\"Point p1: (%d, %d)\n\",p1.x,p1.y);
  %".17" = bitcast [20 x i8]* @"printf_fmt_0" to i8*
  %"p1.x.1" = getelementptr {i32, i32}, {i32, i32}* %".11", i32 0, i32 0
  %"p1.x.load.1" = load i32, i32* %"p1.x.1"
  %".18" = load i32, i32* %"p1.x.1"
  %"p1.y.1" = getelementptr {i32, i32}, {i32, i32}* %".11", i32 0, i32 1
  %"p1.y.load.1" = load i32, i32* %"p1.y.1"
  %".19" = load i32, i32* %"p1.y.1"
  %".20" = call i32 (i8*, ...) @"printf"(i8* %".17", i32 %".18", i32 %".19")
  ; structPoint*p2;
  %".22" = alloca {i32, i32}*, align 8
  ; p2=&p1;// Initialize p2 to point to p1
  store {i32, i32}* %".11", {i32, i32}** %".22"
  ; // Now p2 points to p1, so we can access p1's members through p2
  ; p2->x=30;
  %".27" = load {i32, i32}*, {i32, i32}** %".22"
  %"p2->x" = getelementptr {i32, i32}, {i32, i32}* %".27", i32 0, i32 0
  store i32 30, i32* %"p2->x"
  ; p2->y=40;
  %".30" = load {i32, i32}*, {i32, i32}** %".22"
  %"p2->y" = getelementptr {i32, i32}, {i32, i32}* %".30", i32 0, i32 1
  store i32 40, i32* %"p2->y"
  ; printf(\"Point p2: (%d, %d)\n\",p2->x,p2->y);// p2->x and p2->y now refer to the same memory as p1.x and p1.y
  %".33" = bitcast [20 x i8]* @"printf_fmt_1" to i8*
  %".34" = load {i32, i32}*, {i32, i32}** %".22"
  %"p2->x.1" = getelementptr {i32, i32}, {i32, i32}* %".34", i32 0, i32 0
  %".35" = load i32, i32* %"p2->x.1"
  %".36" = load {i32, i32}*, {i32, i32}** %".22"
  %"p2->y.1" = getelementptr {i32, i32}, {i32, i32}* %".36", i32 0, i32 1
  %".37" = load i32, i32* %"p2->y.1"
  %".38" = call i32 (i8*, ...) @"printf"(i8* %".33", i32 %".35", i32 %".37")
  ; // So the values of p1.x and p1.y have changed
  ; printf(\"Point p1 after p2 modification: (%d, %d)\n\",p1.x,p1.y);
  %".41" = bitcast [42 x i8]* @"printf_fmt_2" to i8*
  %"p1.x.2" = getelementptr {i32, i32}, {i32, i32}* %".11", i32 0, i32 0
  %"p1.x.load.2" = load i32, i32* %"p1.x.2"
  %".42" = load i32, i32* %"p1.x.2"
  %"p1.y.2" = getelementptr {i32, i32}, {i32, i32}* %".11", i32 0, i32 1
  %"p1.y.load.2" = load i32, i32* %"p1.y.2"
  %".43" = load i32, i32* %"p1.y.2"
  %".44" = call i32 (i8*, ...) @"printf"(i8* %".41", i32 %".42", i32 %".43")
  ret i32 0
}

@"Point" = internal global {i32, i32} {i32 0, i32 0}
@"printf_fmt_0" = global [20 x i8] c"Point p1: (%d, %d)\0a\00"
@"printf_fmt_1" = global [20 x i8] c"Point p2: (%d, %d)\0a\00"
@"printf_fmt_2" = global [42 x i8] c"Point p1 after p2 modification: (%d, %d)\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }