; ModuleID = "./test_files/parser_tests/test.c"
target triple = "arm64-apple-darwin24.5.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

%"struct_ListNode" = type {i32, %"struct_ListNode"*, [4 x i8]}
declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

@"struct_ListNode" = internal global %"struct_ListNode" {i32 0, %"struct_ListNode"* null, [4 x i8] [i8 0, i8 0, i8 0, i8 0]}
define dso_local i32 @"main"()
{
entry:
  %".2" = alloca %"struct_ListNode", align 4
  ; structListNodeactual_head;
  %"struct_ListNode.name" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".2", i32 0, i32 2
  ; actual_head.name[0]='h';
  %"struct_ListNode.name.element" = getelementptr [4 x i8], [4 x i8]* %"struct_ListNode.name", i32 0, i32 0
  store i8 104, i8* %"struct_ListNode.name.element"
  %"struct_ListNode.name.1" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".2", i32 0, i32 2
  ; actual_head.name[1]='e';
  %"struct_ListNode.name.element.1" = getelementptr [4 x i8], [4 x i8]* %"struct_ListNode.name.1", i32 0, i32 1
  store i8 101, i8* %"struct_ListNode.name.element.1"
  %"struct_ListNode.name.2" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".2", i32 0, i32 2
  ; actual_head.name[2]='a';
  %"struct_ListNode.name.element.2" = getelementptr [4 x i8], [4 x i8]* %"struct_ListNode.name.2", i32 0, i32 2
  store i8 97, i8* %"struct_ListNode.name.element.2"
  %"struct_ListNode.name.3" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".2", i32 0, i32 2
  ; actual_head.name[3]='d';
  %"struct_ListNode.name.element.3" = getelementptr [4 x i8], [4 x i8]* %"struct_ListNode.name.3", i32 0, i32 3
  store i8 100, i8* %"struct_ListNode.name.element.3"
  %".12" = alloca %"struct_ListNode"*, align 8
  ; structListNode*head;
  store %"struct_ListNode"* %".2", %"struct_ListNode"** %".12"
  ; head=&actual_head;
  %".16" = load %"struct_ListNode"*, %"struct_ListNode"** %".12"
  ; head->val=1;
  %"head->val" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".16", i32 0, i32 0
  store i32 1, i32* %"head->val"
  %".19" = alloca %"struct_ListNode", align 4
  ; structListNodeactual_second;
  %"struct_ListNode.name.4" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".19", i32 0, i32 2
  ; actual_second.name[0]='s';
  %"struct_ListNode.name.element.4" = getelementptr [4 x i8], [4 x i8]* %"struct_ListNode.name.4", i32 0, i32 0
  store i8 115, i8* %"struct_ListNode.name.element.4"
  %"struct_ListNode.name.5" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".19", i32 0, i32 2
  ; actual_second.name[1]='e';
  %"struct_ListNode.name.element.5" = getelementptr [4 x i8], [4 x i8]* %"struct_ListNode.name.5", i32 0, i32 1
  store i8 101, i8* %"struct_ListNode.name.element.5"
  %"struct_ListNode.name.6" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".19", i32 0, i32 2
  ; actual_second.name[2]='c';
  %"struct_ListNode.name.element.6" = getelementptr [4 x i8], [4 x i8]* %"struct_ListNode.name.6", i32 0, i32 2
  store i8 99, i8* %"struct_ListNode.name.element.6"
  %"struct_ListNode.name.7" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".19", i32 0, i32 2
  ; actual_second.name[3]='o';
  %"struct_ListNode.name.element.7" = getelementptr [4 x i8], [4 x i8]* %"struct_ListNode.name.7", i32 0, i32 3
  store i8 111, i8* %"struct_ListNode.name.element.7"
  %".29" = alloca %"struct_ListNode"*, align 8
  ; structListNode*second;
  store %"struct_ListNode"* %".19", %"struct_ListNode"** %".29"
  ; second=&actual_second;
  %"struct_ListNode.val" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".19", i32 0, i32 0
  ; actual_second.val=2;
  store i32 2, i32* %"struct_ListNode.val"
  %".35" = load %"struct_ListNode"*, %"struct_ListNode"** %".12"
  ; head->next=second;
  %"head->next" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".35", i32 0, i32 1
  %".36" = load %"struct_ListNode"*, %"struct_ListNode"** %".29"
  store %"struct_ListNode"* %".36", %"struct_ListNode"** %"head->next"
  %".39" = bitcast [22 x i8]* @"printf_fmt_0" to i8*
  ; printf(\"Second node name: %s\n\",second->name);
  %".40" = load %"struct_ListNode"*, %"struct_ListNode"** %".29"
  %"second->name" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".40", i32 0, i32 2
  %".41" = bitcast [4 x i8]* %"second->name" to i8*
  %".42" = call i32 (i8*, ...) @"printf"(i8* %".39", i8* %".41")
  %".44" = bitcast [21 x i8]* @"printf_fmt_1" to i8*
  ; printf(\"First node name: %s\n\",head->name);
  %".45" = load %"struct_ListNode"*, %"struct_ListNode"** %".12"
  %"head->name" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".45", i32 0, i32 2
  %".46" = bitcast [4 x i8]* %"head->name" to i8*
  %".47" = call i32 (i8*, ...) @"printf"(i8* %".44", i8* %".46")
  %".49" = bitcast [22 x i8]* @"printf_fmt_2" to i8*
  ; printf(\"First node value: %d\n\",head->val);
  %".50" = load %"struct_ListNode"*, %"struct_ListNode"** %".12"
  %"head->val.1" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".50", i32 0, i32 0
  %".51" = load i32, i32* %"head->val.1"
  %".52" = call i32 (i8*, ...) @"printf"(i8* %".49", i32 %".51")
  %".54" = bitcast [23 x i8]* @"printf_fmt_3" to i8*
  ; printf(\"Second node value: %d\n\",second->val);
  %".55" = load %"struct_ListNode"*, %"struct_ListNode"** %".29"
  %"second->val" = getelementptr %"struct_ListNode", %"struct_ListNode"* %".55", i32 0, i32 0
  %".56" = load i32, i32* %"second->val"
  %".57" = call i32 (i8*, ...) @"printf"(i8* %".54", i32 %".56")
  ret i32 0
  ; return0;
}

@"printf_fmt_0" = private constant [22 x i8] c"Second node name: %s\0a\00"
@"printf_fmt_1" = private constant [21 x i8] c"First node name: %s\0a\00"
@"printf_fmt_2" = private constant [22 x i8] c"First node value: %d\0a\00"
@"printf_fmt_3" = private constant [23 x i8] c"Second node value: %d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }