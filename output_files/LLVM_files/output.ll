; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; constintx=5*(3/10+9/10);
  %".3" = alloca i32, align 4
  %".4" = sdiv i32 3, 10
  %".5" = sdiv i32 9, 10
  %".6" = add i32 %".4", %".5"
  %".7" = mul i32 5, %".6"
  store i32 %".7", i32* %".3", align 4
  ; floaty=x*2/(2+1*2/3+x)+8*(8/4);
  %".10" = alloca float, align 4
  %".11" = load i32, i32* %".3"
  %".12" = mul i32 %".11", 2
  %".13" = mul i32 1, 2
  %".14" = sdiv i32 %".13", 3
  %".15" = add i32 2, %".14"
  %".16" = load i32, i32* %".3"
  %".17" = add i32 %".15", %".16"
  %".18" = sdiv i32 %".12", %".17"
  %".19" = sdiv i32 8, 4
  %".20" = mul i32 8, %".19"
  %".21" = add i32 %".18", %".20"
  %".22" = sitofp i32 %".21" to float
  store float %".22", float* %".10", align 4
  ; y=x+y;
  %".25" = load i32, i32* %".3"
  %".26" = sitofp i32 %".25" to float
  %".27" = load float, float* %".10"
  %".28" = fadd float %".26", %".27"
  store float %".28", float* %".10"
  ; intz;
  %".31" = alloca i32, align 4
  ; float*flt_ptr=&y;
  %".33" = alloca float*, align 8
  store float* %".10", float** %".33", align 8
  ; charch='x';
  %".36" = alloca i8, align 1
  store i8 120, i8* %".36", align 1
  ; constint*ptr_to_int=&z;
  %".39" = alloca i32*, align 8
  store i32* %".31", i32** %".39", align 8
  ; ptr_to_int=&x;// this is allowed. The pointer now points to variable x
  store i32* %".3", i32** %".39"
  ; //    *ptr_to_int = 33; // this is NOT allowed!
  ret i32 0
}

!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }