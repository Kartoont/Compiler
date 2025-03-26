; ModuleID = "test_files/parser_tests/if-else-tests/if_test_file_2.c"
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
  %".24" = bitcast [28 x i8]* @"printf_fmt_3" to i8*
  %".25" = call i32 (i8*, ...) @"printf"(i8* %".24")
  br label %"2"
"1":
  %".27" = bitcast [33 x i8]* @"printf_fmt_4" to i8*
  %".28" = call i32 (i8*, ...) @"printf"(i8* %".27")
  br label %"2"
"2":
  ; if(a>b){printf(\"Test 2.1: a is groter dan b\n\");}else if(a==c){printf(\"Test 2.2: a is gelijk aan c\n\");}else if(a!=d){printf(\"Test 2.3: a is niet gelijk aan d\n\");}else{printf(\"Test 2.4: Geen van bovenstaande voorwaarden is waar\n\");}
  %".31" = load i32, i32* %".3"
  %".32" = load i32, i32* %".6"
  %".33" = icmp sgt i32 %".31", %".32"
  %".34" = zext i1 %".33" to i32
  %".35" = icmp ne i32 %".34", 0
  br i1 %".35", label %"5", label %"6"
"5":
  %".37" = bitcast [29 x i8]* @"printf_fmt_8" to i8*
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
  ; if(a<=c){printf(\"Test 3: Buitenste if - a <= c\n\");if(b>d){printf(\"Test 3.1: Geneste if - b > d\n\");}else{printf(\"Test 3.1: Geneste else - b <= d\n\");}if(b==c){printf(\"Test 3.2: Nog een geneste if - b == c\n\");}else if(b>=a+c){printf(\"Test 3.2: Geneste elseif - b >= a + c\n\");if(a*2==b){printf(\"Test 3.2.1: Dubbel geneste if - a * 2 == b\n\");}else{printf(\"Test 3.2.1: Dubbel geneste else - a * 2 != b\n\");}}}
  %".54" = load i32, i32* %".3"
  %".55" = load i32, i32* %".9"
  %".56" = icmp sle i32 %".54", %".55"
  %".57" = zext i1 %".56" to i32
  %".58" = icmp ne i32 %".57", 0
  br i1 %".58", label %"14", label %"15"
"9":
  %".46" = bitcast [29 x i8]* @"printf_fmt_12" to i8*
  %".47" = call i32 (i8*, ...) @"printf"(i8* %".46")
  br label %"11"
"10":
  %".49" = bitcast [29 x i8]* @"printf_fmt_13" to i8*
  %".50" = call i32 (i8*, ...) @"printf"(i8* %".49")
  br label %"11"
"11":
  br label %"7"
"14":
  %".60" = bitcast [31 x i8]* @"printf_fmt_17" to i8*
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
  ; if(a+b>c*2){printf(\"Test 4: a + b > c * 2\n\");}else if((a+c)*2<=b+10){printf(\"Test 4: (a + c) * 2 <= b + 10\n\");}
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
  %".69" = bitcast [30 x i8]* @"printf_fmt_21" to i8*
  %".70" = call i32 (i8*, ...) @"printf"(i8* %".69")
  br label %"20"
"19":
  %".72" = bitcast [33 x i8]* @"printf_fmt_22" to i8*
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
  %".81" = bitcast [39 x i8]* @"printf_fmt_26" to i8*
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
  %".92" = bitcast [39 x i8]* @"printf_fmt_30" to i8*
  %".93" = call i32 (i8*, ...) @"printf"(i8* %".92")
  %".94" = load i32, i32* %".3"
  %".95" = mul i32 %".94", 2
  %".96" = load i32, i32* %".6"
  %".97" = icmp eq i32 %".95", %".96"
  %".98" = zext i1 %".97" to i32
  %".99" = icmp ne i32 %".98", 0
  br i1 %".99", label %"31", label %"32"
"28":
  %".108" = bitcast [39 x i8]* @"printf_fmt_36" to i8*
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
  %".101" = bitcast [44 x i8]* @"printf_fmt_34" to i8*
  %".102" = call i32 (i8*, ...) @"printf"(i8* %".101")
  br label %"33"
"32":
  %".104" = bitcast [46 x i8]* @"printf_fmt_35" to i8*
  %".105" = call i32 (i8*, ...) @"printf"(i8* %".104")
  br label %"33"
"33":
  br label %"29"
"37":
  %".117" = bitcast [44 x i8]* @"printf_fmt_40" to i8*
  %".118" = call i32 (i8*, ...) @"printf"(i8* %".117")
  br label %"39"
"38":
  %".120" = bitcast [46 x i8]* @"printf_fmt_41" to i8*
  %".121" = call i32 (i8*, ...) @"printf"(i8* %".120")
  br label %"39"
"39":
  br label %"29"
"42":
  %".137" = bitcast [23 x i8]* @"printf_fmt_45" to i8*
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
  ; if(a<b&&c==a){printf(\"Test 5: a < b EN c == a\n\");if(b>a||d<c){printf(\"Test 5.1: b > a OF d < c\n\");if(!(a>c)){printf(\"Test 5.1.1: NIET (a > c)\n\");}}}else if(a>=0){if(b/a==2){printf(\"Test 5.2: b / a == 2\n\");}else{printf(\"Test 5.2: b / a != 2\n\");}}else{printf(\"Test 5.3: a < 0\n\");}
  %".158" = load i32, i32* %".3"
  %".159" = load i32, i32* %".6"
  %".160" = icmp slt i32 %".158", %".159"
  %".161" = zext i1 %".160" to i32
  %".162" = load i32, i32* %".3"
  %".163" = load i32, i32* %".6"
  %".164" = icmp slt i32 %".162", %".163"
  %".165" = zext i1 %".164" to i32
  %".166" = icmp ne i32 %".165", 0
  br i1 %".166", label %"51", label %"52"
"46":
  %".150" = bitcast [31 x i8]* @"printf_fmt_49" to i8*
  %".151" = call i32 (i8*, ...) @"printf"(i8* %".150")
  br label %"48"
"47":
  %".153" = bitcast [31 x i8]* @"printf_fmt_50" to i8*
  %".154" = call i32 (i8*, ...) @"printf"(i8* %".153")
  br label %"48"
"48":
  br label %"44"
"51":
  %".168" = load i32, i32* %".9"
  %".169" = load i32, i32* %".3"
  %".170" = icmp eq i32 %".168", %".169"
  %".171" = zext i1 %".170" to i32
  %".172" = icmp ne i32 %".171", 0
  br label %"52"
"52":
  %".174" = phi  i1 [0, %"44"], [%".172", %"51"]
  %".175" = zext i1 %".174" to i32
  %".176" = icmp ne i32 %".175", 0
  br i1 %".176", label %"53", label %"54"
"53":
  %".178" = bitcast [25 x i8]* @"printf_fmt_56" to i8*
  %".179" = call i32 (i8*, ...) @"printf"(i8* %".178")
  %".180" = load i32, i32* %".6"
  %".181" = load i32, i32* %".3"
  %".182" = icmp sgt i32 %".180", %".181"
  %".183" = zext i1 %".182" to i32
  %".184" = load i32, i32* %".6"
  %".185" = load i32, i32* %".3"
  %".186" = icmp sgt i32 %".184", %".185"
  %".187" = zext i1 %".186" to i32
  %".188" = icmp ne i32 %".187", 0
  br i1 %".188", label %"58", label %"57"
"54":
  %".217" = load i32, i32* %".3"
  %".218" = icmp sge i32 %".217", 0
  %".219" = zext i1 %".218" to i32
  %".220" = icmp ne i32 %".219", 0
  br i1 %".220", label %"67", label %"68"
"55":
  ret i32 0
"57":
  %".190" = load float, float* %".12"
  %".191" = load i32, i32* %".9"
  %".192" = sitofp i32 %".191" to float
  %".193" = fcmp olt float %".190", %".192"
  %".194" = zext i1 %".193" to i32
  %".195" = icmp ne i32 %".194", 0
  br label %"58"
"58":
  %".197" = phi  i1 [1, %"53"], [%".195", %"57"]
  %".198" = zext i1 %".197" to i32
  %".199" = icmp ne i32 %".198", 0
  br i1 %".199", label %"59", label %"60"
"59":
  %".201" = bitcast [26 x i8]* @"printf_fmt_62" to i8*
  %".202" = call i32 (i8*, ...) @"printf"(i8* %".201")
  %".203" = load i32, i32* %".3"
  %".204" = load i32, i32* %".9"
  %".205" = icmp sgt i32 %".203", %".204"
  %".206" = zext i1 %".205" to i32
  %".207" = icmp eq i32 %".206", 0
  %".208" = icmp ne i1 %".207", 0
  br i1 %".208", label %"63", label %"64"
"60":
  br label %"61"
"61":
  br label %"55"
"63":
  %".210" = bitcast [26 x i8]* @"printf_fmt_66" to i8*
  %".211" = call i32 (i8*, ...) @"printf"(i8* %".210")
  br label %"65"
"64":
  br label %"65"
"65":
  br label %"61"
"67":
  %".222" = load i32, i32* %".6"
  %".223" = load i32, i32* %".3"
  %".224" = sdiv i32 %".222", %".223"
  %".225" = icmp eq i32 %".224", 2
  %".226" = zext i1 %".225" to i32
  %".227" = icmp ne i32 %".226", 0
  br i1 %".227", label %"70", label %"71"
"68":
  %".236" = load i32, i32* %".6"
  %".237" = load i32, i32* %".3"
  %".238" = sdiv i32 %".236", %".237"
  %".239" = icmp eq i32 %".238", 2
  %".240" = zext i1 %".239" to i32
  %".241" = icmp ne i32 %".240", 0
  br i1 %".241", label %"75", label %"76"
"69":
  br label %"55"
"70":
  %".229" = bitcast [22 x i8]* @"printf_fmt_73" to i8*
  %".230" = call i32 (i8*, ...) @"printf"(i8* %".229")
  br label %"72"
"71":
  %".232" = bitcast [22 x i8]* @"printf_fmt_74" to i8*
  %".233" = call i32 (i8*, ...) @"printf"(i8* %".232")
  br label %"72"
"72":
  br label %"69"
"75":
  %".243" = bitcast [22 x i8]* @"printf_fmt_78" to i8*
  %".244" = call i32 (i8*, ...) @"printf"(i8* %".243")
  br label %"77"
"76":
  %".246" = bitcast [22 x i8]* @"printf_fmt_79" to i8*
  %".247" = call i32 (i8*, ...) @"printf"(i8* %".246")
  br label %"77"
"77":
  br label %"69"
}

@"printf_fmt_3" = global [28 x i8] c"Test 1: a is kleiner dan b\0a\00"
@"printf_fmt_4" = global [33 x i8] c"Test 1: a is niet kleiner dan b\0a\00"
@"printf_fmt_8" = global [29 x i8] c"Test 2.1: a is groter dan b\0a\00"
@"printf_fmt_12" = global [29 x i8] c"Test 2.2: a is gelijk aan c\0a\00"
@"printf_fmt_13" = global [29 x i8] c"Test 2.2: a is gelijk aan c\0a\00"
@"printf_fmt_17" = global [31 x i8] c"Test 3: Buitenste if - a <= c\0a\00"
@"printf_fmt_21" = global [30 x i8] c"Test 3.1: Geneste if - b > d\0a\00"
@"printf_fmt_22" = global [33 x i8] c"Test 3.1: Geneste else - b <= d\0a\00"
@"printf_fmt_26" = global [39 x i8] c"Test 3.2: Nog een geneste if - b == c\0a\00"
@"printf_fmt_30" = global [39 x i8] c"Test 3.2: Geneste elseif - b >= a + c\0a\00"
@"printf_fmt_34" = global [44 x i8] c"Test 3.2.1: Dubbel geneste if - a * 2 == b\0a\00"
@"printf_fmt_35" = global [46 x i8] c"Test 3.2.1: Dubbel geneste else - a * 2 != b\0a\00"
@"printf_fmt_36" = global [39 x i8] c"Test 3.2: Geneste elseif - b >= a + c\0a\00"
@"printf_fmt_40" = global [44 x i8] c"Test 3.2.1: Dubbel geneste if - a * 2 == b\0a\00"
@"printf_fmt_41" = global [46 x i8] c"Test 3.2.1: Dubbel geneste else - a * 2 != b\0a\00"
@"printf_fmt_45" = global [23 x i8] c"Test 4: a + b > c * 2\0a\00"
@"printf_fmt_49" = global [31 x i8] c"Test 4: (a + c) * 2 <= b + 10\0a\00"
@"printf_fmt_50" = global [31 x i8] c"Test 4: (a + c) * 2 <= b + 10\0a\00"
@"printf_fmt_56" = global [25 x i8] c"Test 5: a < b EN c == a\0a\00"
@"printf_fmt_62" = global [26 x i8] c"Test 5.1: b > a OF d < c\0a\00"
@"printf_fmt_66" = global [26 x i8] c"Test 5.1.1: NIET (a > c)\0a\00"
@"printf_fmt_73" = global [22 x i8] c"Test 5.2: b / a == 2\0a\00"
@"printf_fmt_74" = global [22 x i8] c"Test 5.2: b / a != 2\0a\00"
@"printf_fmt_78" = global [22 x i8] c"Test 5.2: b / a == 2\0a\00"
@"printf_fmt_79" = global [22 x i8] c"Test 5.2: b / a != 2\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }