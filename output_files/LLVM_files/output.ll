; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; // Nested while loops
  ; inti=0;
  %".4" = alloca i32, align 4
  store i32 0, i32* %".4", align 4
  ; while(i<3){intj=0;while(j<2){printf(\"Nested while: i=%d, j=%d\n\",i,j);j++;}i++;}
  br label %"0"
"0":
  %".8" = load i32, i32* %".4"
  %".9" = icmp slt i32 %".8", 3
  %".10" = zext i1 %".9" to i32
  %".11" = icmp ne i32 %".10", 0
  br i1 %".11", label %"1", label %"2"
"1":
  %".13" = alloca i32, align 4
  store i32 0, i32* %".13", align 4
  br label %"3"
"2":
  ; // Nested for-do-while
  ; for(intx=0;x<2;x++){inty=0;do{printf(\"For-do-while: x=%d, y=%d\n\",x,y);y++;}while(y<2);}
  %".35" = alloca i32, align 4
  store i32 0, i32* %".35", align 4
  br label %"7"
"3":
  %".16" = load i32, i32* %".13"
  %".17" = icmp slt i32 %".16", 2
  %".18" = zext i1 %".17" to i32
  %".19" = icmp ne i32 %".18", 0
  br i1 %".19", label %"4", label %"5"
"4":
  %".21" = bitcast [27 x i8]* @"printf_fmt_6" to i8*
  %".22" = load i32, i32* %".4"
  %".23" = load i32, i32* %".13"
  %".24" = call i32 (i8*, ...) @"printf"(i8* %".21", i32 %".22", i32 %".23")
  %".25" = load i32, i32* %".13"
  %".26" = add i32 %".25", 1
  store i32 %".26", i32* %".13"
  br label %"3"
"5":
  %".29" = load i32, i32* %".4"
  %".30" = add i32 %".29", 1
  store i32 %".30", i32* %".4"
  br label %"0"
"7":
  %".38" = load i32, i32* %".35"
  %".39" = icmp slt i32 %".38", 2
  %".40" = zext i1 %".39" to i32
  %".41" = icmp ne i32 %".40", 0
  br i1 %".41", label %"8", label %"9"
"8":
  %".43" = alloca i32, align 4
  store i32 0, i32* %".43", align 4
  br label %"10"
"9":
  ret i32 0
"10":
  %".46" = load i32, i32* %".43"
  %".47" = icmp slt i32 %".46", 2
  %".48" = zext i1 %".47" to i32
  br label %"11"
"11":
  %".50" = bitcast [27 x i8]* @"printf_fmt_13" to i8*
  %".51" = load i32, i32* %".35"
  %".52" = load i32, i32* %".43"
  %".53" = call i32 (i8*, ...) @"printf"(i8* %".50", i32 %".51", i32 %".52")
  %".54" = load i32, i32* %".43"
  %".55" = add i32 %".54", 1
  store i32 %".55", i32* %".43"
  %".57" = trunc i32 %".54" to i1
  br i1 %".57", label %"10", label %"12"
"12":
  %".59" = load i32, i32* %".35"
  %".60" = add i32 %".59", 1
  store i32 %".60", i32* %".35"
  br label %"7"
}

@"printf_fmt_6" = global [27 x i8] c"Nested while: i=%d, j=%d\5cn\00"
@"printf_fmt_13" = global [27 x i8] c"For-do-while: x=%d, y=%d\5cn\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }