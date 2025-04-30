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
  ; printf(\"Value of a: %d\n\",a);
  %".11" = bitcast [16 x i8]* @"printf_fmt_0" to i8*
  %".12" = load i32, i32* %".4"
  %".13" = call i32 (i8*, ...) @"printf"(i8* %".11", i32 %".12")
  ; printf(\"Value of a through pointer p_a: %d\n\",*p_a);//    struct Point p1;
  %".15" = bitcast [36 x i8]* @"printf_fmt_1" to i8*
  %".16" = load i32*, i32** %".7"
  %".17" = load i32, i32* %".16"
  %".18" = call i32 (i8*, ...) @"printf"(i8* %".15", i32 %".17")
  ; //
  ; //    p1.x = 10;
  ; //    p1.y = 20;
  ; //    printf("Point p1: (%d, %d)\n", p1.x, p1.y);
  ; //
  ; //    struct Point *p2;
  ; //    p2 = &p1; // Initialize p2 to point to p1
  ; //    // Now p2 points to p1, so we can access p1's members through p2
  ; //    p2->x = 30;
  ; //    p2->y = 40;
  ; //    printf("Point p2: (%d, %d)\n", p2->x, p2->y);
  ; //    // p2->x and p2->y now refer to the same memory as p1.x and p1.y
  ; //    // So the values of p1.x and p1.y have changed
  ; //    printf("Point p1 after p2 modification: (%d, %d)\n", p1.x, p1.y);
  ret i32 0
}

@"Point" = internal global {i32, i32} {i32 0, i32 0}
@"printf_fmt_0" = global [16 x i8] c"Value of a: %d\0a\00"
@"printf_fmt_1" = global [36 x i8] c"Value of a through pointer p_a: %d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }