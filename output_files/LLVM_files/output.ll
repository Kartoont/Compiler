; ModuleID = "test_files/parser_tests/additional_tests/additional_test_file_4.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; intmatrix[2][2]={{1,2},{3,4}};
  %".3" = alloca [2 x [2 x i32]], align 4
  %".4" = alloca [2 x [2 x i32]]
  store [2 x [2 x i32]] [[2 x i32] [i32 1, i32 2], [2 x i32] [i32 3, i32 4]], [2 x [2 x i32]]* %".4"
  %".6" = bitcast [2 x [2 x i32]]* %".3" to i8*
  %".7" = bitcast [2 x [2 x i32]]* %".4" to i8*
  call void @"llvm.memcpy.p0i8.p0i8.i64"(i8* %".6", i8* %".7", i64 16, i1 1)
  store [2 x [2 x i32]] [[2 x i32] [i32 1, i32 2], [2 x i32] [i32 3, i32 4]], [2 x [2 x i32]]* %".3", align 4
  ; printf(\"Matrix element (0,0): %d\n\",matrix[0][0]);
  %".11" = bitcast [27 x i8]* @"printf_fmt_0" to i8*
  %".12" = getelementptr [2 x [2 x i32]], [2 x [2 x i32]]* %".3", i32 0, i32 0, i32 0
  %".13" = load i32, i32* %".12"
  %".14" = call i32 (i8*, ...) @"printf"(i8* %".11", i32 %".13")
  ; printf(\"Matrix element (0,1): %d\n\",matrix[0][1]);
  %".16" = bitcast [27 x i8]* @"printf_fmt_1" to i8*
  %".17" = getelementptr [2 x [2 x i32]], [2 x [2 x i32]]* %".3", i32 0, i32 0, i32 1
  %".18" = load i32, i32* %".17"
  %".19" = call i32 (i8*, ...) @"printf"(i8* %".16", i32 %".18")
  ; printf(\"Matrix element (1,0): %d\n\",matrix[1][0]);
  %".21" = bitcast [27 x i8]* @"printf_fmt_2" to i8*
  %".22" = getelementptr [2 x [2 x i32]], [2 x [2 x i32]]* %".3", i32 0, i32 1, i32 0
  %".23" = load i32, i32* %".22"
  %".24" = call i32 (i8*, ...) @"printf"(i8* %".21", i32 %".23")
  ; printf(\"Matrix element (1,1): %d\n\",matrix[1][1]);
  %".26" = bitcast [27 x i8]* @"printf_fmt_3" to i8*
  %".27" = getelementptr [2 x [2 x i32]], [2 x [2 x i32]]* %".3", i32 0, i32 1, i32 1
  %".28" = load i32, i32* %".27"
  %".29" = call i32 (i8*, ...) @"printf"(i8* %".26", i32 %".28")
  ret i32 0
}

declare void @"llvm.memcpy.p0i8.p0i8.i64"(i8* %".1", i8* %".2", i64 %".3", i1 %".4")

@"printf_fmt_0" = global [27 x i8] c"Matrix element (0,0): %d\5cn\00"
@"printf_fmt_1" = global [27 x i8] c"Matrix element (0,1): %d\5cn\00"
@"printf_fmt_2" = global [27 x i8] c"Matrix element (1,0): %d\5cn\00"
@"printf_fmt_3" = global [27 x i8] c"Matrix element (1,1): %d\5cn\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }