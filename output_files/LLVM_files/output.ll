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
  br label %"0_while_cond"
"0_while_cond":
  %".8" = load i32, i32* %".4"
  %".9" = icmp slt i32 %".8", 3
  %".10" = zext i1 %".9" to i32
  %".11" = icmp ne i32 %".10", 0
  br i1 %".11", label %"1_while_body", label %"2_while_end"
"1_while_body":
  %".13" = alloca i32, align 4
  store i32 0, i32* %".13", align 4
  br label %"3_while_cond"
"2_while_end":
  ; // Nested for-do-while
  ; for(intx=0;x<2;x++){inty=0;do{printf(\"For-do-while: x=%d, y=%d\n\",x,y);y++;}while(y<2);}
  %".35" = alloca i32, align 4
  store i32 0, i32* %".35", align 4
  br label %"7_while_cond"
"3_while_cond":
  %".16" = load i32, i32* %".13"
  %".17" = icmp slt i32 %".16", 2
  %".18" = zext i1 %".17" to i32
  %".19" = icmp ne i32 %".18", 0
  br i1 %".19", label %"4_while_body", label %"5_while_end"
"4_while_body":
  %".21" = bitcast [26 x i8]* @"printf_fmt_6" to i8*
  %".22" = load i32, i32* %".4"
  %".23" = load i32, i32* %".13"
  %".24" = call i32 (i8*, ...) @"printf"(i8* %".21", i32 %".22", i32 %".23")
  %".25" = load i32, i32* %".13"
  %".26" = add i32 %".25", 1
  store i32 %".26", i32* %".13"
  br label %"3_while_cond"
"5_while_end":
  %".29" = load i32, i32* %".4"
  %".30" = add i32 %".29", 1
  store i32 %".30", i32* %".4"
  br label %"0_while_cond"
"7_while_cond":
  %".38" = load i32, i32* %".35"
  %".39" = icmp slt i32 %".38", 2
  %".40" = zext i1 %".39" to i32
  %".41" = icmp ne i32 %".40", 0
  br i1 %".41", label %"8_while_body", label %"9_while_end"
"8_while_body":
  %".43" = alloca i32, align 4
  store i32 0, i32* %".43", align 4
  br label %"11"
"9_while_end":
  ; // Nested do-while-for
  ; inta=0;
  %".66" = alloca i32, align 4
  store i32 0, i32* %".66", align 4
  ; do{for(inti=0;i<2;i++){printf(\"Do-while-for: a=%d, i=%d\n\",a,i);}a++;}while(a<2);
  br label %"15"
"10_for_inc":
  %".60" = load i32, i32* %".35"
  %".61" = add i32 %".60", 1
  store i32 %".61", i32* %".35"
  br label %"7_while_cond"
"11":
  %".46" = bitcast [26 x i8]* @"printf_fmt_14" to i8*
  %".47" = load i32, i32* %".35"
  %".48" = load i32, i32* %".43"
  %".49" = call i32 (i8*, ...) @"printf"(i8* %".46", i32 %".47", i32 %".48")
  %".50" = load i32, i32* %".43"
  %".51" = add i32 %".50", 1
  store i32 %".51", i32* %".43"
  br label %"12"
"12":
  %".54" = load i32, i32* %".43"
  %".55" = icmp slt i32 %".54", 2
  %".56" = zext i1 %".55" to i32
  %".57" = icmp ne i32 %".56", 0
  br i1 %".57", label %"11", label %"13"
"13":
  br label %"10_for_inc"
"15":
  %".70" = alloca i32, align 4
  store i32 0, i32* %".70", align 4
  br label %"18_while_cond"
"16":
  %".91" = load i32, i32* %".66"
  %".92" = icmp slt i32 %".91", 2
  %".93" = zext i1 %".92" to i32
  %".94" = icmp ne i32 %".93", 0
  br i1 %".94", label %"15", label %"17"
"17":
  ret i32 0
"18_while_cond":
  %".73" = load i32, i32* %".70"
  %".74" = icmp slt i32 %".73", 2
  %".75" = zext i1 %".74" to i32
  %".76" = icmp ne i32 %".75", 0
  br i1 %".76", label %"19_while_body", label %"20_while_end"
"19_while_body":
  %".78" = bitcast [26 x i8]* @"printf_fmt_22" to i8*
  %".79" = load i32, i32* %".66"
  %".80" = load i32, i32* %".70"
  %".81" = call i32 (i8*, ...) @"printf"(i8* %".78", i32 %".79", i32 %".80")
  br label %"21_for_inc"
"20_while_end":
  %".87" = load i32, i32* %".66"
  %".88" = add i32 %".87", 1
  store i32 %".88", i32* %".66"
  br label %"16"
"21_for_inc":
  %".83" = load i32, i32* %".70"
  %".84" = add i32 %".83", 1
  store i32 %".84", i32* %".70"
  br label %"18_while_cond"
}

@"printf_fmt_6" = global [26 x i8] c"Nested while: i=%d, j=%d\0a\00"
@"printf_fmt_14" = global [26 x i8] c"For-do-while: x=%d, y=%d\0a\00"
@"printf_fmt_22" = global [26 x i8] c"Do-while-for: a=%d, i=%d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }