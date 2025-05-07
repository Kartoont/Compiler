; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca float, align 4
  store float 0x402e333340000000, float* %".2", align 4
  %".4" = alloca i32, align 4
  store i32 -200, i32* %".4", align 4
  %".6" = alloca float, align 4
  store float 0x4096e2ccc0000000, float* %".6", align 4
  %".8" = alloca i8, align 1
  store i8 55, i8* %".8", align 1
  %".10" = alloca i8, align 1
  store i8 1, i8* %".10", align 1
  %".12" = alloca i8, align 1
  store i8 45632, i8* %".12", align 1
  %".14" = alloca i32, align 4
  store i32 3, i32* %".14", align 4
  %".16" = alloca i32, align 4
  store i32 16, i32* %".16", align 4
  %".18" = alloca i32, align 4
  store i32 4, i32* %".18", align 4
  %".20" = alloca i32, align 4
  store i32 1, i32* %".20", align 4
  %".22" = alloca i32, align 4
  store i32 7, i32* %".22", align 4
  %".24" = alloca i32, align 4
  store i32 -6, i32* %".24", align 4
  %".26" = alloca i32, align 4
  store i32 6, i32* %".26", align 4
  %".28" = alloca i32, align 4
  store i32 0, i32* %".28", align 4
  %".30" = alloca i32, align 4
  store i32 1, i32* %".30", align 4
  %".32" = alloca i32, align 4
  store i32 0, i32* %".32", align 4
  %".34" = alloca float, align 4
  store float 0x402c800000000000, float* %".34", align 4
  %".36" = alloca float, align 4
  store float 0x403f333340000000, float* %".36", align 4
  %".38" = alloca float, align 4
  store float 0x4014000000000000, float* %".38", align 4
  %".40" = alloca float, align 4
  store float 0x408f400000000000, float* %".40", align 4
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