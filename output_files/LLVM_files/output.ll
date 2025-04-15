; ModuleID = "test_files/parser_tests/loop-tests/should_print_once.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; inty=10;
  %".3" = alloca i32, align 4
  store i32 10, i32* %".3", align 4
  ; do{printf(\"This should print once\n\");y++;}while(y<5);
  br label %"0"
"0":
  %".7" = bitcast [24 x i8]* @"printf_fmt_3" to i8*
  %".8" = call i32 (i8*, ...) @"printf"(i8* %".7")
  %".9" = load i32, i32* %".3"
  %".10" = add i32 %".9", 1
  store i32 %".10", i32* %".3"
  br label %"1"
"1":
  %".13" = load i32, i32* %".3"
  %".14" = icmp slt i32 %".13", 5
  %".15" = zext i1 %".14" to i32
  %".16" = trunc i32 %".15" to i1
  br i1 %".16", label %"0", label %"2"
"2":
}

@"printf_fmt_3" = global [24 x i8] c"This should print once\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }