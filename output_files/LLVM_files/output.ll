; ModuleID = "test_files/parser_tests/test_set_1/test_file_8.c"
target triple = "arm64-apple-darwin24.4.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  %".2" = alloca i32, align 4
  store i32 5, i32* %".2", align 4
  %".4" = alloca float, align 4
  %".5" = load i32, i32* %".2"
  %".6" = sitofp i32 %".5" to float
  store float %".6", float* %".4", align 4
  %".8" = alloca i32, align 4
  %".9" = sub i32 0, 32682
  store i32 %".9", i32* %".8", align 4
  %".11" = load i32, i32* %".8"
  %".12" = sitofp i32 %".11" to float
  %".13" = fmul float 0x4040800000000000, %".12"
  %".14" = load i32, i32* %".2"
  %".15" = sitofp i32 %".14" to float
  %".16" = fadd float %".13", %".15"
  store float %".16", float* %".4"
  %".18" = load float, float* %".4"
  %".19" = fmul float %".18", 0x3fe6666660000000
  %".20" = fptosi float %".19" to i32
  store i32 %".20", i32* %".8"
  %".22" = alloca i32, align 4
  %".23" = add i8 97, 122
  %".24" = zext i8 %".23" to i32
  store i32 %".24", i32* %".22", align 4
  %".26" = bitcast [4 x i8]* @"printf_fmt_0" to i8*
  %".27" = load i32, i32* %".22"
  %".28" = call i32 (i8*, ...) @"printf"(i8* %".26", i32 %".27")
  %".29" = bitcast [4 x i8]* @"printf_fmt_1" to i8*
  %".30" = load i32, i32* %".8"
  %".31" = call i32 (i8*, ...) @"printf"(i8* %".29", i32 %".30")
  %".32" = bitcast [4 x i8]* @"printf_fmt_2" to i8*
  %".33" = load float, float* %".4"
  %".34" = fpext float %".33" to double
  %".35" = call i32 (i8*, ...) @"printf"(i8* %".32", double %".34")
  %".36" = bitcast [4 x i8]* @"printf_fmt_3" to i8*
  %".37" = load i32, i32* %".2"
  %".38" = call i32 (i8*, ...) @"printf"(i8* %".36", i32 %".37")
  ret i32 0
}

@"printf_fmt_0" = global [4 x i8] c"%d\0a\00"
@"printf_fmt_1" = global [4 x i8] c"%d\0a\00"
@"printf_fmt_2" = global [4 x i8] c"%f\0a\00"
@"printf_fmt_3" = global [4 x i8] c"%d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }