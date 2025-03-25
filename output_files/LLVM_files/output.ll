; ModuleID = "./test_files/parser_tests/test.c"
target triple = "arm64-apple-darwin24.3.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; inta=10;
  %".3" = alloca i32, align 4
  store i32 10, i32* %".3", align 4
  ; intb=20;// Simpel if-statement
  %".6" = alloca i32, align 4
  store i32 20, i32* %".6", align 4
  ; if(a<b){printf(\"a is kleiner dan b\n\");}// if-else
  ; if(a>b){printf(\"a is groter dan b\n\");}else{printf(\"a is niet groter dan b\n\");}// if - else if - else
  ; if(a==b){printf(\"a is gelijk aan b\n\");}elseif(a<b){printf(\"a is nog steeds kleiner dan b\n\");}else{printf(\"geen van bovenstaande\n\");}// Geneste if
  ; if(a<b){if(a>5){printf(\"a is tussen 5 en b\n\");}}
  ret i32 0
}

!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }