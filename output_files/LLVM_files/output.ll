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
  ; if(a<x){if(b>c||d==a){printf(\"Branch 1.1: b > c OR d == a (should execute)\n\");if(!(c/a==3)){printf(\"Branch 1.1.1: NOT(c / a == 3) (shouldn't execute)\n\");}else{printf(\"Branch 1.1.2: c / a == 3 (should execute)\n\");if(x+y>b+c){printf(\"Branch 1.1.2.1: x + y > b + c (should execute)\n\");}}}else if(x*2<=y+a){printf(\"Branch 1.2: x * 2 <= y + a (shouldn't execute)\n\");}}else{printf(\"Branch 1.3: a >= x (shouldn't execute)\n\");}
  %".24" = load i32, i32* %".3"
  %".25" = sitofp i32 %".24" to float
  %".26" = load float, float* %".15"
  %".27" = fcmp olt float %".25", %".26"
  %".28" = zext i1 %".27" to i32
  %".29" = icmp ne i32 %".28", 0
  br i1 %".29", label %"0", label %"1"
"0":
  %".31" = load i32, i32* %".6"
  %".32" = load i32, i32* %".9"
  %".33" = icmp sgt i32 %".31", %".32"
  %".34" = zext i1 %".33" to i32
  %".35" = load i32, i32* %".6"
  %".36" = load i32, i32* %".9"
  %".37" = icmp sgt i32 %".35", %".36"
  %".38" = zext i1 %".37" to i32
  %".39" = icmp ne i32 %".38", 0
  br i1 %".39", label %"4", label %"3"
"1":
  %".102" = bitcast [40 x i8]* @"printf_fmt_23" to i8*
  %".103" = call i32 (i8*, ...) @"printf"(i8* %".102")
  br label %"2"
"2":
  ; if(a>b&&c<d){printf(\"Branch 2.1: a > b AND c < d (shouldn't execute)\n\");}else if((b-a)*2==c&&d!=0){printf(\"Branch 2.2: (b - a) * 2 == c AND d != 0 (should execute)\n\");if(x/y<1.0){printf(\"Branch 2.2.1: x / y < 1.0 (should execute)\n\");}else if(x/y>2.0){printf(\"Branch 2.2.2: x / y > 2.0 (shouldn't execute)\n\");}else{printf(\"Branch 2.2.3: 1.0 <= x / y <= 2.0 (shouldn't execute)\n\");}}else if(a==d||b!=c){printf(\"Branch 2.3: a == d OR b != c (shouldn't execute due to short-circuit)\n\");}else{printf(\"Branch 2.4: None of the above (shouldn't execute)\n\");}
  %".106" = load i32, i32* %".3"
  %".107" = load i32, i32* %".6"
  %".108" = icmp sgt i32 %".106", %".107"
  %".109" = zext i1 %".108" to i32
  %".110" = load i32, i32* %".3"
  %".111" = load i32, i32* %".6"
  %".112" = icmp sgt i32 %".110", %".111"
  %".113" = zext i1 %".112" to i32
  %".114" = icmp ne i32 %".113", 0
  br i1 %".114", label %"24", label %"25"
"3":
  %".41" = load i32, i32* %".12"
  %".42" = load i32, i32* %".3"
  %".43" = icmp eq i32 %".41", %".42"
  %".44" = zext i1 %".43" to i32
  %".45" = icmp ne i32 %".44", 0
  br label %"4"
"4":
  %".47" = phi  i1 [1, %"0"], [%".45", %"3"]
  %".48" = zext i1 %".47" to i32
  %".49" = icmp ne i32 %".48", 0
  br i1 %".49", label %"5", label %"6"
"5":
  %".51" = bitcast [46 x i8]* @"printf_fmt_8" to i8*
  %".52" = call i32 (i8*, ...) @"printf"(i8* %".51")
  %".53" = load i32, i32* %".9"
  %".54" = load i32, i32* %".3"
  %".55" = sdiv i32 %".53", %".54"
  %".56" = icmp eq i32 %".55", 3
  %".57" = zext i1 %".56" to i32
  %".58" = icmp eq i32 %".57", 0
  %".59" = icmp ne i1 %".58", 0
  br i1 %".59", label %"9", label %"10"
"6":
  %".83" = load float, float* %".15"
  %".84" = sitofp i32 2 to float
  %".85" = fmul float %".83", %".84"
  %".86" = load float, float* %".18"
  %".87" = load i32, i32* %".3"
  %".88" = sitofp i32 %".87" to float
  %".89" = fadd float %".86", %".88"
  %".90" = fcmp ole float %".85", %".89"
  %".91" = zext i1 %".90" to i32
  %".92" = icmp ne i32 %".91", 0
  br i1 %".92", label %"18", label %"19"
"7":
  br label %"2"
"9":
  %".61" = bitcast [51 x i8]* @"printf_fmt_12" to i8*
  %".62" = call i32 (i8*, ...) @"printf"(i8* %".61")
  br label %"11"
"10":
  %".64" = bitcast [43 x i8]* @"printf_fmt_13" to i8*
  %".65" = call i32 (i8*, ...) @"printf"(i8* %".64")
  %".66" = load float, float* %".15"
  %".67" = load float, float* %".18"
  %".68" = fadd float %".66", %".67"
  %".69" = load i32, i32* %".6"
  %".70" = load i32, i32* %".9"
  %".71" = add i32 %".69", %".70"
  %".72" = sitofp i32 %".71" to float
  %".73" = fcmp ogt float %".68", %".72"
  %".74" = zext i1 %".73" to i32
  %".75" = icmp ne i32 %".74", 0
  br i1 %".75", label %"14", label %"15"
"11":
  br label %"7"
"14":
  %".77" = bitcast [48 x i8]* @"printf_fmt_17" to i8*
  %".78" = call i32 (i8*, ...) @"printf"(i8* %".77")
  br label %"16"
"15":
  br label %"16"
"16":
  br label %"11"
"18":
  %".94" = bitcast [48 x i8]* @"printf_fmt_21" to i8*
  %".95" = call i32 (i8*, ...) @"printf"(i8* %".94")
  br label %"20"
"19":
  %".97" = bitcast [48 x i8]* @"printf_fmt_22" to i8*
  %".98" = call i32 (i8*, ...) @"printf"(i8* %".97")
  br label %"20"
"20":
  br label %"7"
"24":
  %".116" = load i32, i32* %".9"
  %".117" = load i32, i32* %".12"
  %".118" = icmp slt i32 %".116", %".117"
  %".119" = zext i1 %".118" to i32
  %".120" = icmp ne i32 %".119", 0
  br label %"25"
"25":
  %".122" = phi  i1 [0, %"2"], [%".120", %"24"]
  %".123" = zext i1 %".122" to i32
  %".124" = icmp ne i32 %".123", 0
  br i1 %".124", label %"26", label %"27"
"26":
  %".126" = bitcast [49 x i8]* @"printf_fmt_29" to i8*
  %".127" = call i32 (i8*, ...) @"printf"(i8* %".126")
  br label %"28"
"27":
  %".129" = load i32, i32* %".6"
  %".130" = load i32, i32* %".3"
  %".131" = sub i32 %".129", %".130"
  %".132" = mul i32 %".131", 2
  %".133" = load i32, i32* %".9"
  %".134" = icmp eq i32 %".132", %".133"
  %".135" = zext i1 %".134" to i32
  %".136" = load i32, i32* %".6"
  %".137" = load i32, i32* %".3"
  %".138" = sub i32 %".136", %".137"
  %".139" = mul i32 %".138", 2
  %".140" = load i32, i32* %".9"
  %".141" = icmp eq i32 %".139", %".140"
  %".142" = zext i1 %".141" to i32
  %".143" = icmp ne i32 %".142", 0
  br i1 %".143", label %"30", label %"31"
"28":
  ; if(a<=d){if(b>=a*2){if(c>b&&x<y){if(!(c/a)&&(d*5/a>=c)){printf(\"Branch 5.1: Deeply nested true condition (should execute)\n\");}else{printf(\"Branch 5.2: Deeply nested false condition (shouldn't execute)\n\");}}else if(c<=b||x>=y){printf(\"Branch 5.3: Middle nested false condition (shouldn't execute)\n\");}}else{printf(\"Branch 5.4: Outer nested false condition (shouldn't execute)\n\");}}
  %".210" = load i32, i32* %".3"
  %".211" = load i32, i32* %".12"
  %".212" = icmp sle i32 %".210", %".211"
  %".213" = zext i1 %".212" to i32
  %".214" = icmp ne i32 %".213", 0
  br i1 %".214", label %"55", label %"56"
"30":
  %".145" = load i32, i32* %".12"
  %".146" = icmp ne i32 %".145", 0
  %".147" = zext i1 %".146" to i32
  %".148" = icmp ne i32 %".147", 0
  br label %"31"
"31":
  %".150" = phi  i1 [0, %"27"], [%".148", %"30"]
  %".151" = zext i1 %".150" to i32
  %".152" = icmp ne i32 %".151", 0
  br i1 %".152", label %"32", label %"33"
"32":
  %".154" = bitcast [58 x i8]* @"printf_fmt_35" to i8*
  %".155" = call i32 (i8*, ...) @"printf"(i8* %".154")
  %".156" = load float, float* %".15"
  %".157" = load float, float* %".18"
  %".158" = fdiv float %".156", %".157"
  %".159" = fcmp olt float %".158", 0x3ff0000000000000
  %".160" = zext i1 %".159" to i32
  %".161" = icmp ne i32 %".160", 0
  br i1 %".161", label %"36", label %"37"
"33":
  %".181" = bitcast [58 x i8]* @"printf_fmt_45" to i8*
  %".182" = call i32 (i8*, ...) @"printf"(i8* %".181")
  %".183" = load float, float* %".15"
  %".184" = load float, float* %".18"
  %".185" = fdiv float %".183", %".184"
  %".186" = fcmp olt float %".185", 0x3ff0000000000000
  %".187" = zext i1 %".186" to i32
  %".188" = icmp ne i32 %".187", 0
  br i1 %".188", label %"46", label %"47"
"34":
  br label %"28"
"36":
  %".163" = bitcast [44 x i8]* @"printf_fmt_39" to i8*
  %".164" = call i32 (i8*, ...) @"printf"(i8* %".163")
  br label %"38"
"37":
  %".166" = load float, float* %".15"
  %".167" = load float, float* %".18"
  %".168" = fdiv float %".166", %".167"
  %".169" = fcmp ogt float %".168", 0x4000000000000000
  %".170" = zext i1 %".169" to i32
  %".171" = icmp ne i32 %".170", 0
  br i1 %".171", label %"40", label %"41"
"38":
  br label %"34"
"40":
  %".173" = bitcast [47 x i8]* @"printf_fmt_43" to i8*
  %".174" = call i32 (i8*, ...) @"printf"(i8* %".173")
  br label %"42"
"41":
  %".176" = bitcast [47 x i8]* @"printf_fmt_44" to i8*
  %".177" = call i32 (i8*, ...) @"printf"(i8* %".176")
  br label %"42"
"42":
  br label %"38"
"46":
  %".190" = bitcast [44 x i8]* @"printf_fmt_49" to i8*
  %".191" = call i32 (i8*, ...) @"printf"(i8* %".190")
  br label %"48"
"47":
  %".193" = load float, float* %".15"
  %".194" = load float, float* %".18"
  %".195" = fdiv float %".193", %".194"
  %".196" = fcmp ogt float %".195", 0x4000000000000000
  %".197" = zext i1 %".196" to i32
  %".198" = icmp ne i32 %".197", 0
  br i1 %".198", label %"50", label %"51"
"48":
  br label %"34"
"50":
  %".200" = bitcast [47 x i8]* @"printf_fmt_53" to i8*
  %".201" = call i32 (i8*, ...) @"printf"(i8* %".200")
  br label %"52"
"51":
  %".203" = bitcast [47 x i8]* @"printf_fmt_54" to i8*
  %".204" = call i32 (i8*, ...) @"printf"(i8* %".203")
  br label %"52"
"52":
  br label %"48"
"55":
  %".216" = load i32, i32* %".6"
  %".217" = load i32, i32* %".3"
  %".218" = mul i32 %".217", 2
  %".219" = icmp sge i32 %".216", %".218"
  %".220" = zext i1 %".219" to i32
  %".221" = icmp ne i32 %".220", 0
  br i1 %".221", label %"58", label %"59"
"56":
  br label %"57"
"57":
  ; if(5+5==10){if((a*b)/c+d==8){printf(\"Branch 6.1: Complex arithmetic true condition (should execute)\n\");}else{printf(\"Branch 6.2: Complex arithmetic false condition (shouldn't execute)\n\");}}
  %".306" = add i32 5, 5
  %".307" = icmp eq i32 %".306", 10
  %".308" = zext i1 %".307" to i32
  %".309" = icmp ne i32 %".308", 0
  br i1 %".309", label %"81", label %"82"
"58":
  %".223" = load i32, i32* %".9"
  %".224" = load i32, i32* %".6"
  %".225" = icmp sgt i32 %".223", %".224"
  %".226" = zext i1 %".225" to i32
  %".227" = load i32, i32* %".9"
  %".228" = load i32, i32* %".6"
  %".229" = icmp sgt i32 %".227", %".228"
  %".230" = zext i1 %".229" to i32
  %".231" = icmp ne i32 %".230", 0
  br i1 %".231", label %"61", label %"62"
"59":
  %".300" = bitcast [62 x i8]* @"printf_fmt_80" to i8*
  %".301" = call i32 (i8*, ...) @"printf"(i8* %".300")
  br label %"60"
"60":
  br label %"57"
"61":
  %".233" = load float, float* %".15"
  %".234" = load float, float* %".18"
  %".235" = fcmp olt float %".233", %".234"
  %".236" = zext i1 %".235" to i32
  %".237" = icmp ne i32 %".236", 0
  br label %"62"
"62":
  %".239" = phi  i1 [0, %"58"], [%".237", %"61"]
  %".240" = zext i1 %".239" to i32
  %".241" = icmp ne i32 %".240", 0
  br i1 %".241", label %"63", label %"64"
"63":
  %".243" = load i32, i32* %".9"
  %".244" = load i32, i32* %".3"
  %".245" = sdiv i32 %".243", %".244"
  %".246" = load i32, i32* %".9"
  %".247" = load i32, i32* %".3"
  %".248" = sdiv i32 %".246", %".247"
  %".249" = icmp ne i32 %".248", 0
  br i1 %".249", label %"66", label %"67"
"64":
  %".272" = load i32, i32* %".9"
  %".273" = load i32, i32* %".6"
  %".274" = icmp sle i32 %".272", %".273"
  %".275" = zext i1 %".274" to i32
  %".276" = load i32, i32* %".9"
  %".277" = load i32, i32* %".6"
  %".278" = icmp sle i32 %".276", %".277"
  %".279" = zext i1 %".278" to i32
  %".280" = icmp ne i32 %".279", 0
  br i1 %".280", label %"74", label %"73"
"65":
  br label %"60"
"66":
  %".251" = load i32, i32* %".12"
  %".252" = mul i32 %".251", 5
  %".253" = load i32, i32* %".3"
  %".254" = sdiv i32 %".252", %".253"
  %".255" = load i32, i32* %".9"
  %".256" = icmp sge i32 %".254", %".255"
  %".257" = zext i1 %".256" to i32
  %".258" = icmp ne i32 %".257", 0
  br label %"67"
"67":
  %".260" = phi  i1 [0, %"63"], [%".258", %"66"]
  %".261" = zext i1 %".260" to i32
  %".262" = icmp eq i32 %".261", 0
  %".263" = icmp ne i1 %".262", 0
  br i1 %".263", label %"68", label %"69"
"68":
  %".265" = bitcast [59 x i8]* @"printf_fmt_71" to i8*
  %".266" = call i32 (i8*, ...) @"printf"(i8* %".265")
  br label %"70"
"69":
  %".268" = bitcast [63 x i8]* @"printf_fmt_72" to i8*
  %".269" = call i32 (i8*, ...) @"printf"(i8* %".268")
  br label %"70"
"70":
  br label %"65"
"73":
  %".282" = load float, float* %".15"
  %".283" = load float, float* %".18"
  %".284" = fcmp oge float %".282", %".283"
  %".285" = zext i1 %".284" to i32
  %".286" = icmp ne i32 %".285", 0
  br label %"74"
"74":
  %".288" = phi  i1 [1, %"64"], [%".286", %"73"]
  %".289" = zext i1 %".288" to i32
  %".290" = icmp ne i32 %".289", 0
  br i1 %".290", label %"75", label %"76"
"75":
  %".292" = bitcast [63 x i8]* @"printf_fmt_78" to i8*
  %".293" = call i32 (i8*, ...) @"printf"(i8* %".292")
  br label %"77"
"76":
  %".295" = bitcast [63 x i8]* @"printf_fmt_79" to i8*
  %".296" = call i32 (i8*, ...) @"printf"(i8* %".295")
  br label %"77"
"77":
  br label %"65"
"81":
  %".311" = load i32, i32* %".3"
  %".312" = load i32, i32* %".6"
  %".313" = mul i32 %".311", %".312"
  %".314" = load i32, i32* %".9"
  %".315" = sdiv i32 %".313", %".314"
  %".316" = load i32, i32* %".12"
  %".317" = add i32 %".315", %".316"
  %".318" = icmp eq i32 %".317", 8
  %".319" = zext i1 %".318" to i32
  %".320" = icmp ne i32 %".319", 0
  br i1 %".320", label %"84", label %"85"
"82":
  br label %"83"
"83":
  ; if(x-7.5==0.0){printf(\"Branch 7.1: Exact float comparison (should execute)\n\");if(x+0.1>y-4.7){printf(\"Branch 7.1.1: Float arithmetic comparison (should execute)\n\");}else{printf(\"Branch 7.1.2: Float arithmetic else branch (shouldn't execute)\n\");}}
  %".331" = load float, float* %".15"
  %".332" = fsub float %".331", 0x401e000000000000
  %".333" = fcmp oeq float %".332",              0x0
  %".334" = zext i1 %".333" to i32
  %".335" = icmp ne i32 %".334", 0
  br i1 %".335", label %"89", label %"90"
"84":
  %".322" = bitcast [64 x i8]* @"printf_fmt_87" to i8*
  %".323" = call i32 (i8*, ...) @"printf"(i8* %".322")
  br label %"86"
"85":
  %".325" = bitcast [68 x i8]* @"printf_fmt_88" to i8*
  %".326" = call i32 (i8*, ...) @"printf"(i8* %".325")
  br label %"86"
"86":
  br label %"83"
"89":
  %".337" = bitcast [53 x i8]* @"printf_fmt_92" to i8*
  %".338" = call i32 (i8*, ...) @"printf"(i8* %".337")
  %".339" = load float, float* %".15"
  %".340" = fadd float %".339", 0x3fb99999a0000000
  %".341" = load float, float* %".18"
  %".342" = fsub float %".341", 0x4012ccccc0000000
  %".343" = fcmp ogt float %".340", %".342"
  %".344" = zext i1 %".343" to i32
  %".345" = icmp ne i32 %".344", 0
  br i1 %".345", label %"93", label %"94"
"90":
  br label %"91"
"91": ret i32 0
"93":
  %".347" = bitcast [60 x i8]* @"printf_fmt_96" to i8*
  %".348" = call i32 (i8*, ...) @"printf"(i8* %".347")
  br label %"95"
"94":
  %".350" = bitcast [64 x i8]* @"printf_fmt_97" to i8*
  %".351" = call i32 (i8*, ...) @"printf"(i8* %".350")
  br label %"95"
"95":
  br label %"91"
}

@"printf_fmt_8" = global [46 x i8] c"Branch 1.1: b > c OR d == a (should execute)\0a\00"
@"printf_fmt_12" = global [51 x i8] c"Branch 1.1.1: NOT(c / a == 3) (shouldn't execute)\0a\00"
@"printf_fmt_13" = global [43 x i8] c"Branch 1.1.2: c / a == 3 (should execute)\0a\00"
@"printf_fmt_17" = global [48 x i8] c"Branch 1.1.2.1: x + y > b + c (should execute)\0a\00"
@"printf_fmt_21" = global [48 x i8] c"Branch 1.2: x * 2 <= y + a (shouldn't execute)\0a\00"
@"printf_fmt_22" = global [48 x i8] c"Branch 1.2: x * 2 <= y + a (shouldn't execute)\0a\00"
@"printf_fmt_23" = global [40 x i8] c"Branch 1.3: a >= x (shouldn't execute)\0a\00"
@"printf_fmt_29" = global [49 x i8] c"Branch 2.1: a > b AND c < d (shouldn't execute)\0a\00"
@"printf_fmt_35" = global [58 x i8] c"Branch 2.2: (b - a) * 2 == c AND d != 0 (should execute)\0a\00"
@"printf_fmt_39" = global [44 x i8] c"Branch 2.2.1: x / y < 1.0 (should execute)\0a\00"
@"printf_fmt_43" = global [47 x i8] c"Branch 2.2.2: x / y > 2.0 (shouldn't execute)\0a\00"
@"printf_fmt_44" = global [47 x i8] c"Branch 2.2.2: x / y > 2.0 (shouldn't execute)\0a\00"
@"printf_fmt_45" = global [58 x i8] c"Branch 2.2: (b - a) * 2 == c AND d != 0 (should execute)\0a\00"
@"printf_fmt_49" = global [44 x i8] c"Branch 2.2.1: x / y < 1.0 (should execute)\0a\00"
@"printf_fmt_53" = global [47 x i8] c"Branch 2.2.2: x / y > 2.0 (shouldn't execute)\0a\00"
@"printf_fmt_54" = global [47 x i8] c"Branch 2.2.2: x / y > 2.0 (shouldn't execute)\0a\00"
@"printf_fmt_71" = global [59 x i8] c"Branch 5.1: Deeply nested true condition (should execute)\0a\00"
@"printf_fmt_72" = global [63 x i8] c"Branch 5.2: Deeply nested false condition (shouldn't execute)\0a\00"
@"printf_fmt_78" = global [63 x i8] c"Branch 5.3: Middle nested false condition (shouldn't execute)\0a\00"
@"printf_fmt_79" = global [63 x i8] c"Branch 5.3: Middle nested false condition (shouldn't execute)\0a\00"
@"printf_fmt_80" = global [62 x i8] c"Branch 5.4: Outer nested false condition (shouldn't execute)\0a\00"
@"printf_fmt_87" = global [64 x i8] c"Branch 6.1: Complex arithmetic true condition (should execute)\0a\00"
@"printf_fmt_88" = global [68 x i8] c"Branch 6.2: Complex arithmetic false condition (shouldn't execute)\0a\00"
@"printf_fmt_92" = global [53 x i8] c"Branch 7.1: Exact float comparison (should execute)\0a\00"
@"printf_fmt_96" = global [60 x i8] c"Branch 7.1.1: Float arithmetic comparison (should execute)\0a\00"
@"printf_fmt_97" = global [64 x i8] c"Branch 7.1.2: Float arithmetic else branch (shouldn't execute)\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }