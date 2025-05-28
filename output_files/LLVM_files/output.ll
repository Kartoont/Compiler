; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)
declare i32 @puts(i8*)

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca i32, align 4
  ; inti=0;
  store i32 0, i32* %".2", align 4
  br label %"0_while_cond"
"0_while_cond":
  %".6" = load i32, i32* %".2"
  %".7" = icmp slt i32 %".6", 3
  %".8" = zext i1 %".7" to i32
  %".9" = icmp ne i32 %".8", 0
  br i1 %".9", label %"1_while_body", label %"2_while_end"
"1_while_body":
  %".11" = alloca i32, align 4
  store i32 0, i32* %".11", align 4
  br label %"3_while_cond"
"2_while_end":
  %".31" = alloca i32, align 4
  store i32 0, i32* %".31", align 4
  br label %"7_while_cond"
"3_while_cond":
  %".14" = load i32, i32* %".11"
  %".15" = icmp slt i32 %".14", 2
  %".16" = zext i1 %".15" to i32
  %".17" = icmp ne i32 %".16", 0
  br i1 %".17", label %"4_while_body", label %"5_while_end"
"4_while_body":
  %".19" = bitcast [26 x i8]* @"printf_fmt_6" to i8*
  %".20" = load i32, i32* %".2"
  %".21" = load i32, i32* %".11"
  %".22" = call i32 (i8*, ...) @"printf"(i8* %".19", i32 %".20", i32 %".21")
  %".23" = load i32, i32* %".11"
  %".24" = add i32 %".23", 1
  store i32 %".24", i32* %".11"
  br label %"3_while_cond"
"5_while_end":
  %".27" = load i32, i32* %".2"
  %".28" = add i32 %".27", 1
  store i32 %".28", i32* %".2"
  br label %"0_while_cond"
"7_while_cond":
  %".34" = load i32, i32* %".31"
  %".35" = icmp slt i32 %".34", 2
  %".36" = zext i1 %".35" to i32
  %".37" = icmp ne i32 %".36", 0
  br i1 %".37", label %"8_while_body", label %"9_while_end"
"8_while_body":
  %".39" = alloca i32, align 4
  store i32 0, i32* %".39", align 4
  br label %"11"
"9_while_end":
  %".60" = alloca i32, align 4
  ; inta=0;
  store i32 0, i32* %".60", align 4
  br label %"15"
"10_for_inc":
  %".56" = load i32, i32* %".31"
  %".57" = add i32 %".56", 1
  store i32 %".57", i32* %".31"
  br label %"7_while_cond"
"11":
  %".42" = bitcast [26 x i8]* @"printf_fmt_14" to i8*
  %".43" = load i32, i32* %".31"
  %".44" = load i32, i32* %".39"
  %".45" = call i32 (i8*, ...) @"printf"(i8* %".42", i32 %".43", i32 %".44")
  %".46" = load i32, i32* %".39"
  %".47" = add i32 %".46", 1
  store i32 %".47", i32* %".39"
  br label %"12"
"12":
  %".50" = load i32, i32* %".39"
  %".51" = icmp slt i32 %".50", 2
  %".52" = zext i1 %".51" to i32
  %".53" = icmp ne i32 %".52", 0
  br i1 %".53", label %"11", label %"13"
"13":
  br label %"10_for_inc"
"15":
  %".64" = alloca i32, align 4
  store i32 0, i32* %".64", align 4
  br label %"18_while_cond"
"16":
  %".85" = load i32, i32* %".60"
  %".86" = icmp slt i32 %".85", 2
  %".87" = zext i1 %".86" to i32
  %".88" = icmp ne i32 %".87", 0
  br i1 %".88", label %"15", label %"17"
"17":
  ret i32 0
  ; return0;
"18_while_cond":
  %".67" = load i32, i32* %".64"
  %".68" = icmp slt i32 %".67", 2
  %".69" = zext i1 %".68" to i32
  %".70" = icmp ne i32 %".69", 0
  br i1 %".70", label %"19_while_body", label %"20_while_end"
"19_while_body":
  %".72" = bitcast [26 x i8]* @"printf_fmt_22" to i8*
  %".73" = load i32, i32* %".60"
  %".74" = load i32, i32* %".64"
  %".75" = call i32 (i8*, ...) @"printf"(i8* %".72", i32 %".73", i32 %".74")
  br label %"21_for_inc"
"20_while_end":
  %".81" = load i32, i32* %".60"
  %".82" = add i32 %".81", 1
  store i32 %".82", i32* %".60"
  br label %"16"
"21_for_inc":
  %".77" = load i32, i32* %".64"
  %".78" = add i32 %".77", 1
  store i32 %".78", i32* %".64"
  br label %"18_while_cond"
}

@"printf_fmt_6" = private constant [26 x i8] c"Nested while: i=%d, j=%d\0a\00"
@"printf_fmt_14" = private constant [26 x i8] c"For-do-while: x=%d, y=%d\0a\00"
@"printf_fmt_22" = private constant [26 x i8] c"Do-while-for: a=%d, i=%d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }