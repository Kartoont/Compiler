; ModuleID = "test_files/parser_tests/enum_tests/enum_test_7.c"
target triple = "arm64-apple-darwin24.4.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca i32, align 4
  store i32 1, i32* %".2", align 4
  %".4" = alloca i32, align 4
  %".5" = add i32 1, 5
  %".6" = add i32 %".5", 2
  store i32 %".6", i32* %".4", align 4
  br label %"0_while_cond"
"0_while_cond":
  %".9" = load i32, i32* %".4"
  %".10" = icmp slt i32 %".9", 10
  %".11" = zext i1 %".10" to i32
  %".12" = icmp ne i32 %".11", 0
  br i1 %".12", label %"1_while_body", label %"2_while_end"
"1_while_body":
  %".14" = alloca i32, align 4
  %".15" = load i32, i32* %".4"
  %".16" = mul i32 %".15", 2
  store i32 %".16", i32* %".14", align 4
  %".18" = load i32, i32* %".4"
  %".19" = icmp sgt i32 %".18", 5
  %".20" = zext i1 %".19" to i32
  %".21" = icmp ne i32 %".20", 0
  br i1 %".21", label %"3", label %"4"
"2_while_end":
  ret i32 0
"3":
  %".23" = load i32, i32* %".14"
  %".24" = load i32, i32* %".4"
  %".25" = mul i32 %".23", %".24"
  store i32 %".25", i32* %".14"
  br label %"4"
"4":
  %".28" = bitcast [4 x i8]* @"printf_fmt_5" to i8*
  %".29" = load i32, i32* %".14"
  %".30" = call i32 (i8*, ...) @"printf"(i8* %".28", i32 %".29")
  %".31" = load i32, i32* %".4"
  %".32" = add i32 %".31", 1
  store i32 %".32", i32* %".4"
  br label %"0_while_cond"
}

@"printf_fmt_5" = private constant [4 x i8] c"%d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }