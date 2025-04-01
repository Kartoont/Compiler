; ModuleID = "test_files/parser_tests/loop-tests/return_loop_test.c"
target triple = "arm64-apple-darwin24.3.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; inti=0;
  %".3" = alloca i32, align 4
  store i32 0, i32* %".3", align 4
  ; while(i<5){i=0;while(i<5){printf(\"i: %d\n\",i);i++;}}
  br label %"0_while_cond"
"0_while_cond":
  %".7" = load i32, i32* %".3"
  %".8" = icmp slt i32 %".7", 5
  %".9" = zext i1 %".8" to i32
  %".10" = icmp ne i32 %".9", 0
  br i1 %".10", label %"1_while_body", label %"2_while_end"
"1_while_body":
  store i32 0, i32* %".3"
  br label %"3_while_cond"
"2_while_end":
  ret i32 0
"3_while_cond":
  %".14" = load i32, i32* %".3"
  %".15" = icmp slt i32 %".14", 5
  %".16" = zext i1 %".15" to i32
  %".17" = icmp ne i32 %".16", 0
  br i1 %".17", label %"4_while_body", label %"5_while_end"
"4_while_body":
  %".19" = bitcast [7 x i8]* @"printf_fmt_6" to i8*
  %".20" = load i32, i32* %".3"
  %".21" = call i32 (i8*, ...) @"printf"(i8* %".19", i32 %".20")
  %".22" = load i32, i32* %".3"
  %".23" = add i32 %".22", 1
  store i32 %".23", i32* %".3"
  br label %"3_while_cond"
"5_while_end":
  ret i32 0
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