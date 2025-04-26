; ModuleID = "test_files/parser_tests/loop-tests/return_loop_test.c"
target triple = "arm64-apple-darwin24.4.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  %".2" = alloca i32, align 4
  store i32 0, i32* %".2", align 4
  br label %"0_while_cond"
"0_while_cond":
  %".5" = load i32, i32* %".2"
  %".6" = icmp slt i32 %".5", 5
  %".7" = zext i1 %".6" to i32
  %".8" = icmp ne i32 %".7", 0
  br i1 %".8", label %"1_while_body", label %"2_while_end"
"1_while_body":
  store i32 0, i32* %".2"
  br label %"3_while_cond"
"2_while_end":
  ret i32 0
"3_while_cond":
  %".12" = load i32, i32* %".2"
  %".13" = icmp slt i32 %".12", 5
  %".14" = zext i1 %".13" to i32
  %".15" = icmp ne i32 %".14", 0
  br i1 %".15", label %"4_while_body", label %"5_while_end"
"4_while_body":
  %".17" = bitcast [7 x i8]* @"printf_fmt_6" to i8*
  %".18" = load i32, i32* %".2"
  %".19" = call i32 (i8*, ...) @"printf"(i8* %".17", i32 %".18")
  %".20" = load i32, i32* %".2"
  %".21" = add i32 %".20", 1
  store i32 %".21", i32* %".2"
  br label %"3_while_cond"
"5_while_end":
  br label %"0_while_cond"
}

@"printf_fmt_6" = global [7 x i8] c"i: %d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }