; ModuleID = "test_files/parser_tests/test_set_3/LLVMTests/WhileTests/test24.c"
target triple = "arm64-apple-darwin24.4.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca i32, align 4
  ; inta=0;
  store i32 0, i32* %".2", align 4
  %".5" = alloca i32, align 4
  ; inti;
  store i32 0, i32* %".5"
  br label %"0_while_cond"
"0_while_cond":
  %".9" = load i32, i32* %".5"
  %".10" = icmp slt i32 %".9", 5
  %".11" = zext i1 %".10" to i32
  %".12" = icmp ne i32 %".11", 0
  br i1 %".12", label %"1_while_body", label %"2_while_end"
"1_while_body":
  %".14" = alloca i32, align 4
  %".15" = load i32, i32* %".5"
  store i32 %".15", i32* %".14", align 4
  %".17" = bitcast [3 x i8]* @"printf_fmt_4" to i8*
  %".18" = load i32, i32* %".14"
  %".19" = call i32 (i8*, ...) @"printf"(i8* %".17", i32 %".18")
  br label %"3_for_inc"
"2_while_end":
  br label %"5_while_cond"
"3_for_inc":
  %".21" = load i32, i32* %".5"
  %".22" = add i32 %".21", 1
  store i32 %".22", i32* %".5"
  br label %"0_while_cond"
"5_while_cond":
  %".26" = load i32, i32* %".2"
  %".27" = icmp slt i32 %".26", 2
  %".28" = zext i1 %".27" to i32
  %".29" = icmp ne i32 %".28", 0
  br i1 %".29", label %"6_while_body", label %"7_while_end"
"6_while_body":
  %".31" = load i32, i32* %".2"
  %".32" = add i32 %".31", 1
  store i32 %".32", i32* %".2"
  %".34" = bitcast [8 x i8]* @"printf_fmt_8" to i8*
  %".35" = load i32, i32* %".2"
  %".36" = call i32 (i8*, ...) @"printf"(i8* %".34", i32 %".35")
  br label %"5_while_cond"
"7_while_end":
  br label %"10_while_cond"
"9.dead_after_continue":
  unreachable
"10_while_cond":
  %".40" = icmp ne i32 1, 0
  br i1 %".40", label %"11_while_body", label %"12_while_end"
"11_while_body":
  br label %"12_while_end"
"12_while_end":
  %".44" = bitcast [7 x i8]* @"printf_fmt_14" to i8*
  ; printf(\"b %d b\",5);
  %".45" = call i32 (i8*, ...) @"printf"(i8* %".44", i32 5)
  ret i32 0
  ; return0;
"13.dead_after_break":
  unreachable
}

@"printf_fmt_4" = private constant [3 x i8] c"%d\00"
@"printf_fmt_8" = private constant [8 x i8] c"a %d a\09\00"
@"printf_fmt_14" = private constant [7 x i8] c"b %d b\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }