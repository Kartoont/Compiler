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
  ; intb=20;
  %".6" = alloca i32, align 4
  store i32 20, i32* %".6", align 4
  ; intc=10;
  %".9" = alloca i32, align 4
  store i32 10, i32* %".9", align 4
  ; floatd=15.5;
  %".12" = alloca float, align 4
  store float 0x402f000000000000, float* %".12", align 4
  ; intx=0;
  %".15" = alloca i32, align 4
  store i32 0, i32* %".15", align 4
  ; if(a<b){printf(\"Test 1: a is kleiner dan b\n\");}else{printf(\"Test 1: a is niet kleiner dan b\n\");}
  %".18" = load i32, i32* %".3"
  %".19" = load i32, i32* %".6"
  %".20" = icmp slt i32 %".18", %".19"
  %".21" = zext i1 %".20" to i32
  %".22" = icmp ne i32 %".21", 0
  br i1 %".22", label %"0", label %"1"
"0":
  %".24" = bitcast [29 x i8]* @"printf_fmt_3" to i8*
  %".25" = call i32 (i8*, ...) @"printf"(i8* %".24")
  br label %"2"
"1":
  %".27" = bitcast [34 x i8]* @"printf_fmt_4" to i8*
  %".28" = call i32 (i8*, ...) @"printf"(i8* %".27")
  br label %"2"
"2":
  ; if(a>b){printf(\"Test 2.1: a is groter dan b\n\");}elseif(a==c){printf(\"Test 2.2: a is gelijk aan c\n\");}elseif(a!=d){printf(\"Test 2.3: a is niet gelijk aan d\n\");}else{printf(\"Test 2.4: Geen van bovenstaande voorwaarden is waar\n\");}
  %".31" = load i32, i32* %".3"
  %".32" = load i32, i32* %".6"
  %".33" = icmp sgt i32 %".31", %".32"
  %".34" = zext i1 %".33" to i32
  %".35" = icmp ne i32 %".34", 0
  br i1 %".35", label %"5", label %"6"
"5":
  %".37" = bitcast [30 x i8]* @"printf_fmt_8" to i8*
  %".38" = call i32 (i8*, ...) @"printf"(i8* %".37")
  br label %"7"
"6":
  %".40" = load i32, i32* %".3"
  %".41" = load i32, i32* %".9"
  %".42" = icmp eq i32 %".40", %".41"
  %".43" = zext i1 %".42" to i32
  %".44" = icmp ne i32 %".43", 0
  br i1 %".44", label %"9", label %"10"
"7":
  ; if(a<=c){printf(\"Test 3: Buitenste if - a <= c\n\");if(b>d){printf(\"Test 3.1: Geneste if - b > d\n\");}else{printf(\"Test 3.1: Geneste else - b <= d\n\");}if(b==c){printf(\"Test 3.2: Nog een geneste if - b == c\n\");}elseif(b>=a+c){printf(\"Test 3.2: Geneste elseif - b >= a + c\n\");if(a*2==b){printf(\"Test 3.2.1: Dubbel geneste if - a * 2 == b\n\");}else{printf(\"Test 3.2.1: Dubbel geneste else - a * 2 != b\n\");}}}
  %".54" = load i32, i32* %".3"
  %".55" = load i32, i32* %".9"
  %".56" = icmp sle i32 %".54", %".55"
  %".57" = zext i1 %".56" to i32
  %".58" = icmp ne i32 %".57", 0
  br i1 %".58", label %"14", label %"15"
"9":
  %".46" = bitcast [30 x i8]* @"printf_fmt_12" to i8*
  %".47" = call i32 (i8*, ...) @"printf"(i8* %".46")
  br label %"11"
"10":
  %".49" = bitcast [30 x i8]* @"printf_fmt_13" to i8*
  %".50" = call i32 (i8*, ...) @"printf"(i8* %".49")
  br label %"11"
"11":
  br label %"7"
"14":
  %".60" = bitcast [32 x i8]* @"printf_fmt_17" to i8*
  %".61" = call i32 (i8*, ...) @"printf"(i8* %".60")
  %".62" = load i32, i32* %".6"
  %".63" = sitofp i32 %".62" to float
  %".64" = load float, float* %".12"
  %".65" = fcmp ogt float %".63", %".64"
  %".66" = zext i1 %".65" to i32
  %".67" = icmp ne i32 %".66", 0
  br i1 %".67", label %"18", label %"19"
"15":
  br label %"16"
"16":
  ; if(a+b>c*2){printf(\"Test 4: a + b > c * 2\n\");}elseif((a+c)*2<=b+10){printf(\"Test 4: (a + c) * 2 <= b + 10\n\");}
  %".128" = load i32, i32* %".3"
  %".129" = load i32, i32* %".6"
  %".130" = add i32 %".128", %".129"
  %".131" = load i32, i32* %".9"
  %".132" = mul i32 %".131", 2
  %".133" = icmp sgt i32 %".130", %".132"
  %".134" = zext i1 %".133" to i32
  %".135" = icmp ne i32 %".134", 0
  br i1 %".135", label %"42", label %"43"
"18":
  %".69" = bitcast [31 x i8]* @"printf_fmt_21" to i8*
  %".70" = call i32 (i8*, ...) @"printf"(i8* %".69")
  br label %"20"
"19":
  %".72" = bitcast [34 x i8]* @"printf_fmt_22" to i8*
  %".73" = call i32 (i8*, ...) @"printf"(i8* %".72")
  br label %"20"
"20":
  %".75" = load i32, i32* %".6"
  %".76" = load i32, i32* %".9"
  %".77" = icmp eq i32 %".75", %".76"
  %".78" = zext i1 %".77" to i32
  %".79" = icmp ne i32 %".78", 0
  br i1 %".79", label %"23", label %"24"
"23":
  %".81" = bitcast [40 x i8]* @"printf_fmt_26" to i8*
  %".82" = call i32 (i8*, ...) @"printf"(i8* %".81")
  br label %"25"
"24":
  %".84" = load i32, i32* %".6"
  %".85" = load i32, i32* %".3"
  %".86" = load i32, i32* %".9"
  %".87" = add i32 %".85", %".86"
  %".88" = icmp sge i32 %".84", %".87"
  %".89" = zext i1 %".88" to i32
  %".90" = icmp ne i32 %".89", 0
  br i1 %".90", label %"27", label %"28"
"25":
  br label %"16"
"27":
  %".92" = bitcast [40 x i8]* @"printf_fmt_30" to i8*
  %".93" = call i32 (i8*, ...) @"printf"(i8* %".92")
  %".94" = load i32, i32* %".3"
  %".95" = mul i32 %".94", 2
  %".96" = load i32, i32* %".6"
  %".97" = icmp eq i32 %".95", %".96"
  %".98" = zext i1 %".97" to i32
  %".99" = icmp ne i32 %".98", 0
  br i1 %".99", label %"31", label %"32"
"28":
  %".108" = bitcast [40 x i8]* @"printf_fmt_36" to i8*
  %".109" = call i32 (i8*, ...) @"printf"(i8* %".108")
  %".110" = load i32, i32* %".3"
  %".111" = mul i32 %".110", 2
  %".112" = load i32, i32* %".6"
  %".113" = icmp eq i32 %".111", %".112"
  %".114" = zext i1 %".113" to i32
  %".115" = icmp ne i32 %".114", 0
  br i1 %".115", label %"37", label %"38"
"29":
  br label %"25"
"31":
  %".101" = bitcast [45 x i8]* @"printf_fmt_34" to i8*
  %".102" = call i32 (i8*, ...) @"printf"(i8* %".101")
  br label %"33"
"32":
  %".104" = bitcast [47 x i8]* @"printf_fmt_35" to i8*
  %".105" = call i32 (i8*, ...) @"printf"(i8* %".104")
  br label %"33"
"33":
  br label %"29"
"37":
  %".117" = bitcast [45 x i8]* @"printf_fmt_40" to i8*
  %".118" = call i32 (i8*, ...) @"printf"(i8* %".117")
  br label %"39"
"38":
  %".120" = bitcast [47 x i8]* @"printf_fmt_41" to i8*
  %".121" = call i32 (i8*, ...) @"printf"(i8* %".120")
  br label %"39"
"39":
  br label %"29"
"42":
  %".137" = bitcast [24 x i8]* @"printf_fmt_45" to i8*
  %".138" = call i32 (i8*, ...) @"printf"(i8* %".137")
  br label %"44"
"43":
  %".140" = load i32, i32* %".3"
  %".141" = load i32, i32* %".9"
  %".142" = add i32 %".140", %".141"
  %".143" = mul i32 %".142", 2
  %".144" = load i32, i32* %".6"
  %".145" = add i32 %".144", 10
  %".146" = icmp sle i32 %".143", %".145"
  %".147" = zext i1 %".146" to i32
  %".148" = icmp ne i32 %".147", 0
  br i1 %".148", label %"46", label %"47"
"44":
  ; if(a<b&&c==a){printf(\"Test 5: a < b EN c == a\n\");if(b>a||d<c){printf(\"Test 5.1: b > a OF d < c\n\");if(!(a>c)){printf(\"Test 5.1.1: NIET (a > c)\n\");}}}elseif(a>=0){if(b/a==2){printf(\"Test 5.2: b / a == 2\n\");}else{printf(\"Test 5.2: b / a != 2\n\");}}else{printf(\"Test 5.3: a < 0\n\");}
  %".158" = load i32, i32* %".3"
  %".159" = load i32, i32* %".6"
  %".160" = icmp slt i32 %".158", %".159"
  %".161" = zext i1 %".160" to i32
  %".162" = icmp ne i32 %".161", 0
  br i1 %".162", label %"51", label %"52"
"46":
  %".150" = bitcast [32 x i8]* @"printf_fmt_49" to i8*
  %".151" = call i32 (i8*, ...) @"printf"(i8* %".150")
  br label %"48"
"47":
  %".153" = bitcast [32 x i8]* @"printf_fmt_50" to i8*
  %".154" = call i32 (i8*, ...) @"printf"(i8* %".153")
  br label %"48"
"48":
  br label %"44"
"51":
  %".164" = load i32, i32* %".9"
  %".165" = load i32, i32* %".3"
  %".166" = icmp eq i32 %".164", %".165"
  %".167" = zext i1 %".166" to i32
  %".168" = icmp ne i32 %".167", 0
  br label %"52"
"52":
  %".170" = phi  i1 [0, %"44"], [%".168", %"51"]
  %".171" = zext i1 %".170" to i32
  %".172" = icmp ne i32 %".171", 0
  br i1 %".172", label %"53", label %"54"
"53":
  %".174" = bitcast [26 x i8]* @"printf_fmt_56" to i8*
  %".175" = call i32 (i8*, ...) @"printf"(i8* %".174")
  %".176" = load i32, i32* %".6"
  %".177" = load i32, i32* %".3"
  %".178" = icmp sgt i32 %".176", %".177"
  %".179" = zext i1 %".178" to i32
  %".180" = icmp ne i32 %".179", 0
  br i1 %".180", label %"58", label %"57"
"54":
  %".209" = load i32, i32* %".3"
  %".210" = icmp sge i32 %".209", 0
  %".211" = zext i1 %".210" to i32
  %".212" = icmp ne i32 %".211", 0
  br i1 %".212", label %"67", label %"68"
"55":
  ret i32 0
"57":
  %".182" = load float, float* %".12"
  %".183" = load i32, i32* %".9"
  %".184" = sitofp i32 %".183" to float
  %".185" = fcmp olt float %".182", %".184"
  %".186" = zext i1 %".185" to i32
  %".187" = icmp ne i32 %".186", 0
  br label %"58"
"58":
  %".189" = phi  i1 [1, %"53"], [%".187", %"57"]
  %".190" = zext i1 %".189" to i32
  %".191" = icmp ne i32 %".190", 0
  br i1 %".191", label %"59", label %"60"
"59":
  %".193" = bitcast [27 x i8]* @"printf_fmt_62" to i8*
  %".194" = call i32 (i8*, ...) @"printf"(i8* %".193")
  %".195" = load i32, i32* %".3"
  %".196" = load i32, i32* %".9"
  %".197" = icmp sgt i32 %".195", %".196"
  %".198" = zext i1 %".197" to i32
  %".199" = icmp eq i32 %".198", 0
  %".200" = icmp ne i1 %".199", 0
  br i1 %".200", label %"63", label %"64"
"60":
  br label %"61"
"61":
  br label %"55"
"63":
  %".202" = bitcast [27 x i8]* @"printf_fmt_66" to i8*
  %".203" = call i32 (i8*, ...) @"printf"(i8* %".202")
  br label %"65"
"64":
  br label %"65"
"65":
  br label %"61"
"67":
  %".214" = load i32, i32* %".6"
  %".215" = load i32, i32* %".3"
  %".216" = sdiv i32 %".214", %".215"
  %".217" = icmp eq i32 %".216", 2
  %".218" = zext i1 %".217" to i32
  %".219" = icmp ne i32 %".218", 0
  br i1 %".219", label %"70", label %"71"
"68":
  %".228" = load i32, i32* %".6"
  %".229" = load i32, i32* %".3"
  %".230" = sdiv i32 %".228", %".229"
  %".231" = icmp eq i32 %".230", 2
  %".232" = zext i1 %".231" to i32
  %".233" = icmp ne i32 %".232", 0
  br i1 %".233", label %"75", label %"76"
"69":
  br label %"55"
"70":
  %".221" = bitcast [23 x i8]* @"printf_fmt_73" to i8*
  %".222" = call i32 (i8*, ...) @"printf"(i8* %".221")
  br label %"72"
"71":
  %".224" = bitcast [23 x i8]* @"printf_fmt_74" to i8*
  %".225" = call i32 (i8*, ...) @"printf"(i8* %".224")
  br label %"72"
"72":
  br label %"69"
"75":
  %".235" = bitcast [23 x i8]* @"printf_fmt_78" to i8*
  %".236" = call i32 (i8*, ...) @"printf"(i8* %".235")
  br label %"77"
"76":
  %".238" = bitcast [23 x i8]* @"printf_fmt_79" to i8*
  %".239" = call i32 (i8*, ...) @"printf"(i8* %".238")
  br label %"77"
"77":
  br label %"69"
}

@"printf_fmt_3" = global [29 x i8] c"Test 1: a is kleiner dan b\5cn\00"
@"printf_fmt_4" = global [34 x i8] c"Test 1: a is niet kleiner dan b\5cn\00"
@"printf_fmt_8" = global [30 x i8] c"Test 2.1: a is groter dan b\5cn\00"
@"printf_fmt_12" = global [30 x i8] c"Test 2.2: a is gelijk aan c\5cn\00"
@"printf_fmt_13" = global [30 x i8] c"Test 2.2: a is gelijk aan c\5cn\00"
@"printf_fmt_17" = global [32 x i8] c"Test 3: Buitenste if - a <= c\5cn\00"
@"printf_fmt_21" = global [31 x i8] c"Test 3.1: Geneste if - b > d\5cn\00"
@"printf_fmt_22" = global [34 x i8] c"Test 3.1: Geneste else - b <= d\5cn\00"
@"printf_fmt_26" = global [40 x i8] c"Test 3.2: Nog een geneste if - b == c\5cn\00"
@"printf_fmt_30" = global [40 x i8] c"Test 3.2: Geneste elseif - b >= a + c\5cn\00"
@"printf_fmt_34" = global [45 x i8] c"Test 3.2.1: Dubbel geneste if - a * 2 == b\5cn\00"
@"printf_fmt_35" = global [47 x i8] c"Test 3.2.1: Dubbel geneste else - a * 2 != b\5cn\00"
@"printf_fmt_36" = global [40 x i8] c"Test 3.2: Geneste elseif - b >= a + c\5cn\00"
@"printf_fmt_40" = global [45 x i8] c"Test 3.2.1: Dubbel geneste if - a * 2 == b\5cn\00"
@"printf_fmt_41" = global [47 x i8] c"Test 3.2.1: Dubbel geneste else - a * 2 != b\5cn\00"
@"printf_fmt_45" = global [24 x i8] c"Test 4: a + b > c * 2\5cn\00"
@"printf_fmt_49" = global [32 x i8] c"Test 4: (a + c) * 2 <= b + 10\5cn\00"
@"printf_fmt_50" = global [32 x i8] c"Test 4: (a + c) * 2 <= b + 10\5cn\00"
@"printf_fmt_56" = global [26 x i8] c"Test 5: a < b EN c == a\5cn\00"
@"printf_fmt_62" = global [27 x i8] c"Test 5.1: b > a OF d < c\5cn\00"
@"printf_fmt_66" = global [27 x i8] c"Test 5.1.1: NIET (a > c)\5cn\00"
@"printf_fmt_73" = global [23 x i8] c"Test 5.2: b / a == 2\5cn\00"
@"printf_fmt_74" = global [23 x i8] c"Test 5.2: b / a != 2\5cn\00"
@"printf_fmt_78" = global [23 x i8] c"Test 5.2: b / a == 2\5cn\00"
@"printf_fmt_79" = global [23 x i8] c"Test 5.2: b / a != 2\5cn\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }