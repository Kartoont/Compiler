; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; intarr[3]={1,2,3};
  %".3" = alloca [3 x i32], align 4
  %".4" = alloca [3 x i32]
  store [3 x i32] [i32 1, i32 2, i32 3], [3 x i32]* %".4"
  %".6" = bitcast [3 x i32]* %".3" to i8*
  %".7" = bitcast [3 x i32]* %".4" to i8*
  call void @"llvm.memcpy.p0i8.p0i8.i64"(i8* %".6", i8* %".7", i64 12, i1 1)
  store [3 x i32] [i32 1, i32 2, i32 3], [3 x i32]* %".3", align 4
  ; int*p=arr;
  %".11" = alloca i32*, align 8
  %".12" = getelementptr [3 x i32], [3 x i32]* %".3", i32 0, i32 0
  store i32* %".12", i32** %".11", align 8
  ; intresult=*(p++);
  %".15" = alloca i32, align 4
  %".16" = load i32*, i32** %".11"
  %".17" = getelementptr i32, i32* %".16", i32 1
  store i32* %".17", i32** %".11"
  %".19" = load i32, i32* %".16"
  store i32 %".19", i32* %".15", align 4
  ; intresult2=*(p+1);
  %".22" = alloca i32, align 4
  %".23" = load i32*, i32** %".11"
  %".24" = getelementptr i32, i32* %".23", i32 1
  %".25" = load i32, i32* %".24"
  store i32 %".25", i32* %".22", align 4
  ; printf(\"%d \n\",result);
  %".28" = bitcast [6 x i8]* @"printf_fmt_0" to i8*
  %".29" = load i32, i32* %".15"
  %".30" = call i32 (i8*, ...) @"printf"(i8* %".28", i32 %".29")
  ; printf(\"%d\",result2);
  %".32" = bitcast [3 x i8]* @"printf_fmt_1" to i8*
  %".33" = load i32, i32* %".22"
  %".34" = call i32 (i8*, ...) @"printf"(i8* %".32", i32 %".33")
  ret i32 0
}

declare void @"llvm.memcpy.p0i8.p0i8.i64"(i8* %".1", i8* %".2", i64 %".3", i1 %".4")

@"printf_fmt_0" = global [6 x i8] c"%d \5cn\00"
@"printf_fmt_1" = global [3 x i8] c"%d\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }