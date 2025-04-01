; ModuleID = "./test_files/parser_tests/test.c"
target triple = "arm64-apple-darwin24.3.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; inta=5;
  %".3" = alloca i32, align 4
  store i32 5, i32* %".3", align 4
  ; intb=10;
  %".6" = alloca i32, align 4
  store i32 10, i32* %".6", align 4
  ; intc=15;
  %".9" = alloca i32, align 4
  store i32 15, i32* %".9", align 4
  ; intd=5;
  %".12" = alloca i32, align 4
  store i32 5, i32* %".12", align 4
  ; floatx=7.5;
  %".15" = alloca float, align 4
  store float 0x401e000000000000, float* %".15", align 4
  ; floaty=12.3;
  %".18" = alloca float, align 4
  store float 0x40289999a0000000, float* %".18", align 4
  ; intresult=0;
  %".21" = alloca i32, align 4
  store i32 0, i32* %".21", align 4
  ; if(a<=d){if(b>=a*2){if(c>b&&x<y){if(!(c/a)&&(d*5/a>=c)){printf(\"Branch 5.1: Deeply nested true condition (should execute)\n\");}else{printf(\"Branch 5.2: Deeply nested false condition (shouldn't execute)\n\");}}else if(c<=b||x>=y){printf(\"Branch 5.3: Middle nested false condition (shouldn't execute)\n\");}}else{printf(\"Branch 5.4: Outer nested false condition (shouldn't execute)\n\");}}
  %".24" = load i32, i32* %".3"
  %".25" = load i32, i32* %".12"
  %".26" = icmp sle i32 %".24", %".25"
  %".27" = zext i1 %".26" to i32
  %".28" = icmp ne i32 %".27", 0
  br i1 %".28", label %"0", label %"1"
"0":
  %".30" = load i32, i32* %".6"
  %".31" = load i32, i32* %".3"
  %".32" = mul i32 %".31", 2
  %".33" = icmp sge i32 %".30", %".32"
  %".34" = zext i1 %".33" to i32
  %".35" = icmp ne i32 %".34", 0
  br i1 %".35", label %"2", label %"4"
"1":
  ret i32 0
"2":
  %".37" = load i32, i32* %".9"
  %".38" = load i32, i32* %".6"
  %".39" = icmp sgt i32 %".37", %".38"
  %".40" = zext i1 %".39" to i32
  %".41" = icmp ne i32 %".40", 0
  br i1 %".41", label %"5", label %"6"
"3":
  br label %"1"
"4":
  %".99" = bitcast [62 x i8]* @"printf_fmt_21" to i8*
  %".100" = call i32 (i8*, ...) @"printf"(i8* %".99")
  br label %"3"
"5":
  %".43" = load float, float* %".15"
  %".44" = load float, float* %".18"
  %".45" = fcmp olt float %".43", %".44"
  %".46" = zext i1 %".45" to i32
  %".47" = icmp ne i32 %".46", 0
  br label %"6"
"6":
  %".49" = phi  i1 [0, %"2"], [%".47", %"5"]
  %".50" = zext i1 %".49" to i32
  %".51" = icmp ne i32 %".50", 0
  br i1 %".51", label %"7", label %"9"
"7":
  %".53" = load i32, i32* %".9"
  %".54" = load i32, i32* %".3"
  %".55" = sdiv i32 %".53", %".54"
  %".56" = icmp ne i32 %".55", 0
  br i1 %".56", label %"10", label %"11"
"8":
  br label %"3"
"9":
  %".79" = load i32, i32* %".9"
  %".80" = load i32, i32* %".6"
  %".81" = icmp sle i32 %".79", %".80"
  %".82" = zext i1 %".81" to i32
  %".83" = icmp ne i32 %".82", 0
  br i1 %".83", label %"18", label %"17"
"10":
  %".58" = load i32, i32* %".12"
  %".59" = mul i32 %".58", 5
  %".60" = load i32, i32* %".3"
  %".61" = sdiv i32 %".59", %".60"
  %".62" = load i32, i32* %".9"
  %".63" = icmp sge i32 %".61", %".62"
  %".64" = zext i1 %".63" to i32
  %".65" = icmp ne i32 %".64", 0
  br label %"11"
"11":
  %".67" = phi  i1 [0, %"7"], [%".65", %"10"]
  %".68" = zext i1 %".67" to i32
  %".69" = icmp eq i32 %".68", 0
  %".70" = icmp ne i1 %".69", 0
  br i1 %".70", label %"12", label %"14"
"12":
  %".72" = bitcast [59 x i8]* @"printf_fmt_15" to i8*
  %".73" = call i32 (i8*, ...) @"printf"(i8* %".72")
  br label %"13"
"13":
  br label %"8"
"14":
  %".75" = bitcast [63 x i8]* @"printf_fmt_16" to i8*
  %".76" = call i32 (i8*, ...) @"printf"(i8* %".75")
  br label %"13"
"17":
  %".85" = load float, float* %".15"
  %".86" = load float, float* %".18"
  %".87" = fcmp oge float %".85", %".86"
  %".88" = zext i1 %".87" to i32
  %".89" = icmp ne i32 %".88", 0
  br label %"18"
"18":
  %".91" = phi  i1 [1, %"9"], [%".89", %"17"]
  %".92" = zext i1 %".91" to i32
  %".93" = icmp ne i32 %".92", 0
  br i1 %".93", label %"19", label %"8"
"19":
  %".95" = bitcast [63 x i8]* @"printf_fmt_20" to i8*
  %".96" = call i32 (i8*, ...) @"printf"(i8* %".95")
  br label %"8"
}

@"printf_fmt_15" = global [59 x i8] c"Branch 5.1: Deeply nested true condition (should execute)\0a\00"
@"printf_fmt_16" = global [63 x i8] c"Branch 5.2: Deeply nested false condition (shouldn't execute)\0a\00"
@"printf_fmt_20" = global [63 x i8] c"Branch 5.3: Middle nested false condition (shouldn't execute)\0a\00"
@"printf_fmt_21" = global [62 x i8] c"Branch 5.4: Outer nested false condition (shouldn't execute)\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }