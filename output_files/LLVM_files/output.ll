; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; inti=0;
  %".3" = alloca i32, align 4
  store i32 0, i32* %".3", align 4
  ; while(i<10){if(i==4){break;}printf(\"%d\n\",i);i++;}
  br label %"0_while_cond"
"0_while_cond":
  %".7" = load i32, i32* %".3"
  %".8" = icmp slt i32 %".7", 10
  %".9" = zext i1 %".8" to i32
  %".10" = icmp ne i32 %".9", 0
  br i1 %".10", label %"1_while_body", label %"2_while_end"
"1_while_body":
  %".12" = load i32, i32* %".3"
  %".13" = icmp eq i32 %".12", 4
  %".14" = zext i1 %".13" to i32
  %".15" = icmp ne i32 %".14", 0
  br i1 %".15", label %"3", label %"4"
"2_while_end":
  ret i32 0
"3":
  br label %"2_while_end"
"4":
  br label %"5"
"5":
  %".20" = bitcast [4 x i8]* @"printf_fmt_7" to i8*
  %".21" = load i32, i32* %".3"
  %".22" = call i32 (i8*, ...) @"printf"(i8* %".20", i32 %".21")
  %".23" = load i32, i32* %".3"
  %".24" = add i32 %".23", 1
  store i32 %".24", i32* %".3"
  br label %"0_while_cond"
"6":
  unreachable
}

@"printf_fmt_7" = global [4 x i8] c"%d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }