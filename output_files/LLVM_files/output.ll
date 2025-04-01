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
  ; if(a>b&&c<d){printf(\"Branch 2.1: a > b AND c < d \n\");}else if((b-a)*2==c&&d!=0){printf(\"Branch 2.2: (b - a) * 2 == c AND d != 0 (should execute)\n\");if(x/y<1.0){printf(\"Branch 2.2.1: x / y < 1.0 \n\");}else if(x/y>2.0){printf(\"Branch 2.2.2: x / y > 2.0 \n\");}else{printf(\"Branch 2.2.3: 1.0 <= x / y <= 2.0 \n\");}}else if(a==d||b!=c){printf(\"Branch 2.3: a == d OR b != c\n\");}else{printf(\"Branch 2.4: None of the above \n\");}
  %".24" = load i32, i32* %".3"
  %".25" = load i32, i32* %".6"
  %".26" = icmp sgt i32 %".24", %".25"
  %".27" = zext i1 %".26" to i32
  %".28" = icmp ne i32 %".27", 0
  br i1 %".28", label %"0", label %"1"
"0":
  %".30" = load i32, i32* %".9"
  %".31" = load i32, i32* %".12"
  %".32" = icmp slt i32 %".30", %".31"
  %".33" = zext i1 %".32" to i32
  %".34" = icmp ne i32 %".33", 0
  br label %"1"
"1":
  %".36" = phi  i1 [0, %"entry"], [%".34", %"0"]
  %".37" = zext i1 %".36" to i32
  %".38" = icmp ne i32 %".37", 0
  br i1 %".38", label %"2", label %"3"
"2":
  %".40" = bitcast [30 x i8]* @"printf_fmt_5" to i8*
  %".41" = call i32 (i8*, ...) @"printf"(i8* %".40")
  br label %"4"
"3":
  %".43" = bitcast [32 x i8]* @"printf_fmt_6" to i8*
  %".44" = call i32 (i8*, ...) @"printf"(i8* %".43")
  br label %"4"
"4":
  ret i32 0
}

@"printf_fmt_5" = global [30 x i8] c"Branch 2.1: a > b AND c < d \0a\00"
@"printf_fmt_6" = global [32 x i8] c"Branch 2.4: None of the above \0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }