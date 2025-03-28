; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; if(1){printf(\"1 is true\n\");}else{printf(\"1 is false\n\");}
  %".3" = icmp ne i32 1, 0
  br i1 %".3", label %"0", label %"1"
"0":
  %".5" = bitcast [11 x i8]* @"printf_fmt_3" to i8*
  %".6" = call i32 (i8*, ...) @"printf"(i8* %".5")
  br label %"2"
"1":
  %".8" = bitcast [12 x i8]* @"printf_fmt_4" to i8*
  %".9" = call i32 (i8*, ...) @"printf"(i8* %".8")
  br label %"2"
"2":
  ; intx=2;
  %".12" = alloca i32, align 4
  store i32 2, i32* %".12", align 4
  ; switch(x){case1:printf(\"x is 1\n\");//            break;case2:printf(\"x is 2\n\");break;case3:printf(\"x is 3\n\");break;default:printf(\"x is not 1, 2, or 3\n\");}
  %".15" = load i32, i32* %".12"
  %".16" = icmp eq i32 %".15", 1
  %".17" = zext i1 %".16" to i32
  %".18" = icmp ne i32 %".17", 0
  br i1 %".18", label %"5", label %"6"
"5":
  %".20" = bitcast [8 x i8]* @"printf_fmt_8" to i8*
  %".21" = call i32 (i8*, ...) @"printf"(i8* %".20")
  %".22" = bitcast [8 x i8]* @"printf_fmt_9" to i8*
  %".23" = call i32 (i8*, ...) @"printf"(i8* %".22")
  br label %"7"
"6":
  br label %"7"
"7":
  ret i32 0
}

@"printf_fmt_3" = global [11 x i8] c"1 is true\0a\00"
@"printf_fmt_4" = global [12 x i8] c"1 is false\0a\00"
@"printf_fmt_8" = global [8 x i8] c"x is 1\0a\00"
@"printf_fmt_9" = global [8 x i8] c"x is 2\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }