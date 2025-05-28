; //typedef int int32_t;
; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)
declare i32 @puts(i8*)

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca i32, align 4
  ; intx=6;
  store i32 6, i32* %".2", align 4
  %".5" = alloca i32, align 4
  ; inty=7;
  store i32 7, i32* %".5", align 4
  %".8" = bitcast [20 x i8]* @"printf_fmt_0" to i8*
  ; printf(\"Point p1: (%d, %d)\n\",x,y);
  %".9" = load i32, i32* %".2"
  %".10" = load i32, i32* %".5"
  %".11" = call i32 (i8*, ...) @"printf"(i8* %".8", i32 %".9", i32 %".10")
  store i32 10, i32* %".2"
  ; x=10;
  store i32 20, i32* %".5"
  ; y=20;
  ; //
  %".18" = bitcast [20 x i8]* @"printf_fmt_0" to i8*
  ; printf(\"Point p1: (%d, %d)\n\",x,y);
  %".19" = load i32, i32* %".2"
  %".20" = load i32, i32* %".5"
  %".21" = call i32 (i8*, ...) @"printf"(i8* %".18", i32 %".19", i32 %".20")
  ; //    int *p2;
  ; //    p2 = &x;
  ; //    *p2 = 6;
  ; //    printf("Point p2: (%d, %d)\n", *p2, *(p2 + 1));
  ret i32 0
  ; return0;
}

@"printf_fmt_0" = private constant [20 x i8] c"Point p1: (%d, %d)\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }