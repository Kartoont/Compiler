; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca i32, align 4
  ; int32_tx=6;
  store i32 6, i32* %".2", align 4
  ; //    printf("Point p1: (%d, %d)\n", x, y);
  %".6" = alloca i32, align 4
  ; int32_ty=7;
  store i32 7, i32* %".6", align 4
  store i32 10, i32* %".2"
  ; x=10;
  ; //    printf("Point p1: (%d, %d)\n", x, y);
  store i32 20, i32* %".6"
  ; y=20;
  %".14" = alloca i32*, align 8
  ; int32_t*p2;
  store i32* %".2", i32** %".14"
  ; p2=&x;
  ; //    printf("Point p2: (%d, %d)\n", *p2, *(p2 + 1));
  %".19" = load i32*, i32** %".14"
  ; *p2=6;
  store i32 6, i32* %".19"
  ret i32 0
  ; return0;
}
