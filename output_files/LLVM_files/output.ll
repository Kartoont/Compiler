; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

%"struct_ListNode" = type {i32, %"struct_ListNode"*, [2 x i8]}
declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

@"struct_ListNode" = internal global %"struct_ListNode" {i32 0, %"struct_ListNode"* null, [2 x i8] [i8 0, i8 0]}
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
  %".7" = load %"struct_ListNode"*, %"struct_ListNode"** %".3"
  %"head->name" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".7", i32 0, i32 2
  %"head.name.element" = getelementptr [2 x i8], [2 x i8]* %"head->name", i32 0, i32 0
  store i8 65, i8* %"head.name.element"
  %".9" = load %"struct_ListNode"*, %"struct_ListNode"** %".3"
  %"head->name.1" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".9", i32 0, i32 2
  %"head.name.element.1" = getelementptr [2 x i8], [2 x i8]* %"head->name.1", i32 0, i32 1
  store i8 66, i8* %"head.name.element.1"
  ; //    struct ListNode *second;
  ; //    second = &actual_second; // If we comment this line, the code shouldn't not compile, but it does and prints 4.
  ; //    actual_second.val = 2;
  ; //    head->next = second;
  ; //    second->name[0] = 'C';
  ; //    second->name[1] = 'D';
  %".17" = bitcast [22 x i8]* @"printf_fmt_0" to i8*
  %".18" = load %"struct_ListNode"*, %"struct_ListNode"** %".3"
  %"head->val.1" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".18", i32 0, i32 0
  %"head->val.load.1" = load i32, i32* %"head->val.1"
  %".19" = load i32, i32* %"head->val.1"
  %".20" = call i32 (i8*, ...) @"printf"(i8* %".17", i32 %".19")
  %".21" = bitcast [21 x i8]* @"printf_fmt_1" to i8*
  %".22" = load %"struct_ListNode"*, %"struct_ListNode"** %".3"
  %"head->name.2" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".22", i32 0, i32 2
  %"head->name.load" = load [2 x i8], [2 x i8]* %"head->name.2"
  %".23" = bitcast [2 x i8]* %"head->name.2" to i8*
  %".24" = call i32 (i8*, ...) @"printf"(i8* %".21", i8* %".23")
  ret i32 0
}

@"printf_fmt_0" = private constant [22 x i8] c"First node value: %d\0a\00"
@"printf_fmt_1" = private constant [21 x i8] c"First node name: %s\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }