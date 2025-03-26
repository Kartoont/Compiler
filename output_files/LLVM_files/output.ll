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
  ; printf(\"result=%d\n\",result=a+b);
  %".24" = bitcast [11 x i8]* @"printf_fmt_0" to i8*
  %".25" = load i32, i32* %".3"
  %".26" = load i32, i32* %".6"
  %".27" = add i32 %".25", %".26"
  store i32 %".27", i32* %".21"
  %".29" = call i32 (i8*, ...) @"printf"(i8* %".24", i32 %".27")
  ; printf(\"result=%d\n\",result=result*2);
  %".31" = bitcast [11 x i8]* @"printf_fmt_1" to i8*
  %".32" = load i32, i32* %".21"
  %".33" = mul i32 %".32", 2
  store i32 %".33", i32* %".21"
  %".35" = call i32 (i8*, ...) @"printf"(i8* %".31", i32 %".33")
  ret i32 0
}

@"printf_fmt_0" = global [11 x i8] c"result=%d\0a\00"
@"printf_fmt_1" = global [11 x i8] c"result=%d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }