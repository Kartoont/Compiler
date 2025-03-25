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
  ; floatb=20;
  %".6" = alloca float, align 4
  %".7" = sitofp i32 20 to float
  store float %".7", float* %".6", align 4
  ; if(a<b){printf(\"a is kleiner dan b\n\");}
  %".10" = load i32, i32* %".3"
  %".11" = sitofp i32 %".10" to float
  %".12" = load float, float* %".6"
  %".13" = icmp slt float %".11", %".12"
  %".14" = zext i1 %".13" to i32
  %".15" = icmp ne i32 %".14", 0
  br i1 %".15", label %"0", label %"1"
"0":
  %".17" = bitcast [21 x i8]* @"printf_fmt_3" to i8*
  %".18" = call i32 (i8*, ...) @"printf"(i8* %".17")
  br label %"2"
"1":
  br label %"2"
"2":
  ; if(a>b){printf(\"a is groter dan b\n\");}else{printf(\"a is niet groter dan b\n\");}
  %".22" = load i32, i32* %".3"
  %".23" = sitofp i32 %".22" to float
  %".24" = load float, float* %".6"
  %".25" = icmp sgt float %".23", %".24"
  %".26" = zext i1 %".25" to i32
  %".27" = icmp ne i32 %".26", 0
  br i1 %".27", label %"4", label %"5"
"4":
  %".29" = bitcast [20 x i8]* @"printf_fmt_7" to i8*
  %".30" = call i32 (i8*, ...) @"printf"(i8* %".29")
  br label %"6"
"5":
  %".32" = bitcast [25 x i8]* @"printf_fmt_8" to i8*
  %".33" = call i32 (i8*, ...) @"printf"(i8* %".32")
  br label %"6"
"6":
  ; if(a==b){printf(\"a is gelijk aan b\n\");}elseif(a<b){printf(\"a is nog steeds kleiner dan b\n\");}else{printf(\"geen van bovenstaande\n\");}
  %".36" = load i32, i32* %".3"
  %".37" = sitofp i32 %".36" to float
  %".38" = load float, float* %".6"
  %".39" = icmp eq float %".37", %".38"
  %".40" = zext i1 %".39" to i32
  %".41" = icmp ne i32 %".40", 0
  br i1 %".41", label %"9", label %"10"
"9":
  %".43" = bitcast [20 x i8]* @"printf_fmt_12" to i8*
  %".44" = call i32 (i8*, ...) @"printf"(i8* %".43")
  br label %"11"
"10":
  %".46" = load i32, i32* %".3"
  %".47" = sitofp i32 %".46" to float
  %".48" = load float, float* %".6"
  %".49" = icmp slt float %".47", %".48"
  %".50" = zext i1 %".49" to i32
  %".51" = icmp ne i32 %".50", 0
  br i1 %".51", label %"13", label %"14"
"11":
  ; if(a<b){if(a<5){printf(\"a is tussen 5 en b\n\");}else{printf(\"a is niet tussen 5 en b\n\");}}
  %".61" = load i32, i32* %".3"
  %".62" = sitofp i32 %".61" to float
  %".63" = load float, float* %".6"
  %".64" = icmp slt float %".62", %".63"
  %".65" = zext i1 %".64" to i32
  %".66" = icmp ne i32 %".65", 0
  br i1 %".66", label %"18", label %"19"
"13":
  %".53" = bitcast [32 x i8]* @"printf_fmt_16" to i8*
  %".54" = call i32 (i8*, ...) @"printf"(i8* %".53")
  br label %"15"
"14":
  %".56" = bitcast [32 x i8]* @"printf_fmt_17" to i8*
  %".57" = call i32 (i8*, ...) @"printf"(i8* %".56")
  br label %"15"
"15":
  br label %"11"
"18":
  %".68" = load i32, i32* %".3"
  %".69" = icmp slt i32 %".68", 5
  %".70" = zext i1 %".69" to i32
  %".71" = icmp ne i32 %".70", 0
  br i1 %".71", label %"21", label %"22"
"19":
  br label %"20"
"20":
  ret i32 0
"21":
  %".73" = bitcast [21 x i8]* @"printf_fmt_24" to i8*
  %".74" = call i32 (i8*, ...) @"printf"(i8* %".73")
  br label %"23"
"22":
  %".76" = bitcast [26 x i8]* @"printf_fmt_25" to i8*
  %".77" = call i32 (i8*, ...) @"printf"(i8* %".76")
  br label %"23"
"23":
  br label %"20"
}

@"printf_fmt_3" = global [21 x i8] c"a is kleiner dan b\5cn\00"
@"printf_fmt_7" = global [20 x i8] c"a is groter dan b\5cn\00"
@"printf_fmt_8" = global [25 x i8] c"a is niet groter dan b\5cn\00"
@"printf_fmt_12" = global [20 x i8] c"a is gelijk aan b\5cn\00"
@"printf_fmt_16" = global [32 x i8] c"a is nog steeds kleiner dan b\5cn\00"
@"printf_fmt_17" = global [32 x i8] c"a is nog steeds kleiner dan b\5cn\00"
@"printf_fmt_24" = global [21 x i8] c"a is tussen 5 en b\5cn\00"
@"printf_fmt_25" = global [26 x i8] c"a is niet tussen 5 en b\5cn\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }