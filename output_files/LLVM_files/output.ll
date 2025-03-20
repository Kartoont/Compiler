; ModuleID = "test_files/parser_tests/test.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; inta[2][3]={{1,2,3},{4,5,6}};
  %".3" = alloca [2 x [3 x i32]], align 4
  %".4" = alloca [2 x [3 x i32]]
  store [2 x [3 x i32]] [[3 x i32] [i32 1, i32 2, i32 3], [3 x i32] [i32 4, i32 5, i32 6]], [2 x [3 x i32]]* %".4"
  %".6" = bitcast [2 x [3 x i32]]* %".3" to i8*
  %".7" = bitcast [2 x [3 x i32]]* %".4" to i8*
  call void @"llvm.memcpy.p0i8.p0i8.i64"(i8* %".6", i8* %".7", i64 24, i1 1)
  store [2 x [3 x i32]] [[3 x i32] [i32 1, i32 2, i32 3], [3 x i32] [i32 4, i32 5, i32 6]], [2 x [3 x i32]]* %".3", align 4
  ; scanf(\"%d\",&a[0][0]);
  %".11" = bitcast [3 x i8]* @"scanf_fmt_0" to i8*
  %".12" = getelementptr [2 x [3 x i32]], [2 x [3 x i32]]* %".3", i32 0, i32 0, i32 0
  %".13" = call i32 (i8*, ...) @"scanf"(i8* %".11", i32* %".12")
  ; printf(\"%d\n\",a[0][0]);
  %".15" = bitcast [5 x i8]* @"printf_fmt_1" to i8*
  %".16" = getelementptr [2 x [3 x i32]], [2 x [3 x i32]]* %".3", i32 0, i32 0, i32 0
  %".17" = load i32, i32* %".16"
  %".18" = call i32 (i8*, ...) @"printf"(i8* %".15", i32 %".17")
  ret i32 0
}

declare void @"llvm.memcpy.p0i8.p0i8.i64"(i8* %".1", i8* %".2", i64 %".3", i1 %".4")

@"scanf_fmt_0" = global [3 x i8] c"%d\00"
@"printf_fmt_1" = global [5 x i8] c"%d\5cn\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }