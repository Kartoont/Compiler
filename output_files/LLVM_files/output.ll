; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"()
{
entry:
  ; //    printf("Before does_not_change: %d\n", m);
  %".3" = alloca i32, align 4
  ; intm=5;
  store i32 5, i32* %".3", align 4
  ; //    printf("After does_not_change: %d\n", m);
  %".7" = alloca i32, align 4
  ; intresult=does_not_change_value_via_address(m);
  %".8" = load i32, i32* %".3"
  %".9" = call i32 @"does_not_change_value_via_address"(i32 %".8")
  store i32 %".9", i32* %".7", align 4
  ret i32 0
  ; return0;
}
define dso_local i32 @"does_not_change_value_via_address"(i32 %"n")
{
entry:
  %"n.1" = alloca i32, align 4
  store i32 %"n", i32* %"n.1"
  store i32 20, i32* %"n.1"
  %".5" = load i32, i32* %"n.1"
  ret i32 %".5"
}
