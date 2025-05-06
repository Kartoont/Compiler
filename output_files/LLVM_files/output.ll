; ModuleID = "test_files/parser_tests/struct_tests/struct_test_3.c"
target triple = "arm64-apple-darwin24.4.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

%"struct_ListNode" = type {i32, %"struct_ListNode"*}
declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

@"struct_ListNode" = internal global %"struct_ListNode" {i32 0, %"struct_ListNode"* null}
define dso_local i32 @"main"()
{
entry:
  %".2" = alloca %"struct_ListNode", align 4
  %".3" = alloca %"struct_ListNode"*, align 8
  store %"struct_ListNode"* %".2", %"struct_ListNode"** %".3"
  %".5" = load %"struct_ListNode"*, %"struct_ListNode"** %".3"
  %"head->val" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".5", i32 0, i32 0
  %"head->val.load" = load i32, i32* %"head->val"
  store i32 1, i32* %"head->val"
  %".7" = alloca %"struct_ListNode", align 4
  %".8" = alloca %"struct_ListNode"*, align 8
  store %"struct_ListNode"* %".7", %"struct_ListNode"** %".8"
  %"actual_second.val" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".7", i32 0, i32 0
  %"actual_second.val.load" = load i32, i32* %"actual_second.val"
  store i32 2, i32* %"actual_second.val"
  %".11" = load %"struct_ListNode"*, %"struct_ListNode"** %".3"
  %"head->next" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".11", i32 0, i32 1
  %"head->next.load" = load %"struct_ListNode"*, %"struct_ListNode"** %"head->next"
  %".12" = load %"struct_ListNode"*, %"struct_ListNode"** %".8"
  store %"struct_ListNode"* %".12", %"struct_ListNode"** %"head->next"
  %".14" = bitcast [22 x i8]* @"printf_fmt_0" to i8*
  %".15" = load %"struct_ListNode"*, %"struct_ListNode"** %".3"
  %"head->val.1" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".15", i32 0, i32 0
  %"head->val.load.1" = load i32, i32* %"head->val.1"
  %".16" = load i32, i32* %"head->val.1"
  %".17" = call i32 (i8*, ...) @"printf"(i8* %".14", i32 %".16")
  %".18" = bitcast [23 x i8]* @"printf_fmt_1" to i8*
  %".19" = load %"struct_ListNode"*, %"struct_ListNode"** %".8"
  %"second->val" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".19", i32 0, i32 0
  %"second->val.load" = load i32, i32* %"second->val"
  %".20" = load i32, i32* %"second->val"
  %".21" = call i32 (i8*, ...) @"printf"(i8* %".18", i32 %".20")
  ret i32 0
}

@"printf_fmt_0" = private constant [22 x i8] c"First node value: %d\0a\00"
@"printf_fmt_1" = private constant [23 x i8] c"Second node value: %d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }