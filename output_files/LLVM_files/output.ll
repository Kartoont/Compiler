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
  ; structListNodeactual_head;
  %".4" = alloca %"struct_ListNode"*, align 8
  ; structListNode*head;
  store %"struct_ListNode"* %".2", %"struct_ListNode"** %".4"
  ; head=&actual_head;
  %".8" = load %"struct_ListNode"*, %"struct_ListNode"** %".4"
  ; head->val=1;
  %"head->val" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".8", i32 0, i32 0
  store i32 1, i32* %"head->val"
  %".11" = alloca %"struct_ListNode", align 4
  ; structListNodeactual_second;
  %".13" = alloca %"struct_ListNode"*, align 8
  ; structListNode*second;
  ; // If we comment this line, the code shouldn't not compile, but it does and prints 4.
  store %"struct_ListNode"* %".11", %"struct_ListNode"** %".13"
  ; second=&actual_second;
  %"actual_second.val" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".11", i32 0, i32 0
  ; actual_second.val=2;
  store i32 2, i32* %"actual_second.val"
  %".20" = load %"struct_ListNode"*, %"struct_ListNode"** %".4"
  ; head->next=second;
  %"head->next" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".20", i32 0, i32 1
  %".21" = load %"struct_ListNode"*, %"struct_ListNode"** %".13"
  store %"struct_ListNode"* %".21", %"struct_ListNode"** %"head->next"
  %".24" = bitcast [22 x i8]* @"printf_fmt_0" to i8*
  ; printf(\"First node value: %d\n\",head->val);
  %".25" = load %"struct_ListNode"*, %"struct_ListNode"** %".4"
  %"head->val.1" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".25", i32 0, i32 0
  %".26" = load i32, i32* %"head->val.1"
  %".27" = call i32 (i8*, ...) @"printf"(i8* %".24", i32 %".26")
  %".29" = bitcast [23 x i8]* @"printf_fmt_1" to i8*
  ; printf(\"Second node value: %d\n\",second->val);
  %".30" = load %"struct_ListNode"*, %"struct_ListNode"** %".13"
  %"second->val" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".30", i32 0, i32 0
  %".31" = load i32, i32* %"second->val"
  %".32" = call i32 (i8*, ...) @"printf"(i8* %".29", i32 %".31")
  ret i32 0
  ; return0;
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