; ModuleID = "input.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; intnumbers[5]={10,20,30,40,50};
  %".3" = alloca [5 x i32], align 4
  %".4" = alloca [5 x i32]
  store [5 x i32] [i32 10, i32 20, i32 30, i32 40, i32 50], [5 x i32]* %".4"
  %".6" = bitcast [5 x i32]* %".3" to i8*
  %".7" = bitcast [5 x i32]* %".4" to i8*
  call void @"llvm.memcpy.p0i8.p0i8.i64"(i8* %".6", i8* %".7", i64 20, i1 1)
  store [5 x i32] [i32 10, i32 20, i32 30, i32 40, i32 50], [5 x i32]* %".3", align 4
  ; int*p;// Assignment
  %".11" = alloca i32*, align 8
  ; p=numbers;
  %".13" = getelementptr [5 x i32], [5 x i32]* %".3", i32 0, i32 0
  store i32* %".13", i32** %".11"
  ; printf(\"Initial p points to: %d\n\",*p);// Null assignment
  %".16" = bitcast [26 x i8]* @"printf_fmt_0" to i8*
  %".17" = load i32*, i32** %".11"
  %".18" = load i32, i32* %".17"
  %".19" = call i32 (i8*, ...) @"printf"(i8* %".16", i32 %".18")
  ; p=0;// Re-assignment
  %".21" = inttoptr i32 0 to i32*
  store i32* %".21", i32** %".11"
  ; p=numbers;
  %".24" = getelementptr [5 x i32], [5 x i32]* %".3", i32 0, i32 0
  store i32* %".24", i32** %".11"
  ; p=p+2;
  %".27" = load i32*, i32** %".11"
  %".28" = getelementptr i32, i32* %".27", i32 2
  store i32* %".28", i32** %".11"
  ; printf(\"After reassignment: %d\n\",*p);
  %".31" = bitcast [25 x i8]* @"printf_fmt_1" to i8*
  %".32" = load i32*, i32** %".11"
  %".33" = load i32, i32* %".32"
  %".34" = call i32 (i8*, ...) @"printf"(i8* %".31", i32 %".33")
  ret i32 0
}

declare void @"llvm.memcpy.p0i8.p0i8.i64"(i8* %".1", i8* %".2", i64 %".3", i1 %".4")

@"printf_fmt_0" = global [26 x i8] c"Initial p points to: %d\5cn\00"
@"printf_fmt_1" = global [25 x i8] c"After reassignment: %d\5cn\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }