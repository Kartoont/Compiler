; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca i8, align 1
  store i8 97, i8* %".2", align 1
  %".4" = alloca [3 x i8], align 1
  %".5" = alloca [3 x i8]
  store [3 x i8] [i8 97, i8 98, i8 0], [3 x i8]* %".5"
  %".7" = bitcast [3 x i8]* %".4" to i8*
  %".8" = bitcast [3 x i8]* %".5" to i8*
  call void @"llvm.memcpy.p0i8.p0i8.i64"(i8* %".7", i8* %".8", i64 3, i1 1)
  store [3 x i8] [i8 97, i8 98, i8 0], [3 x i8]* %".4", align 1
  %".11" = bitcast [3 x i8]* @"printf_fmt_0" to i8*
  %".12" = load [3 x i8], [3 x i8]* %".4"
  %".13" = getelementptr [3 x i8], [3 x i8]* %".4", i32 0, i32 0
  %".14" = call i32 (i8*, ...) @"printf"(i8* %".11", i8* %".13")
  ret i32 0
}

declare void @"llvm.memcpy.p0i8.p0i8.i64"(i8* %".1", i8* %".2", i64 %".3", i1 %".4")

@"printf_fmt_0" = private constant [3 x i8] c"%s\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }