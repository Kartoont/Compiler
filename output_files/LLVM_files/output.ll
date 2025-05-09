; // Functie die het maximum van twee getallen retourneert
; ModuleID = "./test_files/parser_tests/test.c"
target triple = "arm64-apple-darwin24.4.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"max"(i32 %"a", i32 %"b")
{
entry:
  %"a.1" = alloca i32, align 4
  store i32 %"a", i32* %"a.1"
  %"b.1" = alloca i32, align 4
  store i32 %"b", i32* %"b.1"
  %".6" = load i32, i32* %"a.1"
  %".7" = load i32, i32* %"b.1"
  %".8" = icmp sgt i32 %".6", %".7"
  %".9" = zext i1 %".8" to i32
  %".10" = icmp ne i32 %".9", 0
  br i1 %".10", label %"0", label %"2"
"0":
  ; //        return a;
  br label %"1"
"1":
  ret i32 0
"2":
  %".14" = load i32, i32* %"b.1"
  ret i32 %".14"
}

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca i32, align 4
  ; intx=10;
  store i32 10, i32* %".2", align 4
  %".5" = alloca i32, align 4
  ; inty=20;
  store i32 20, i32* %".5", align 4
  %".8" = alloca i32, align 4
  ; intresultaat=max(x,y);
  %".9" = load i32, i32* %".2"
  %".10" = load i32, i32* %".5"
  %".11" = call i32 @"max"(i32 %".9", i32 %".10")
  store i32 %".11", i32* %".8", align 4
  %".14" = bitcast [20 x i8]* @"printf_fmt_3" to i8*
  ; printf(\"Het maximum is: %d\n\",resultaat);
  %".15" = load i32, i32* %".8"
  %".16" = call i32 (i8*, ...) @"printf"(i8* %".14", i32 %".15")
  ret i32 0
  ; return0;
}

@"printf_fmt_3" = private constant [20 x i8] c"Het maximum is: %d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }