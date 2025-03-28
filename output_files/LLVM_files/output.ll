; ModuleID = "./test_files/parser_tests/test.c"
target triple = "arm64-apple-darwin24.3.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; // Test scope of loop variables
  ; intsum=0;
  %".4" = alloca i32, align 4
  store i32 0, i32* %".4", align 4
  ; for(inti=0;i<5;i++){sum=sum+i;}
  %".7" = alloca i32, align 4
  store i32 0, i32* %".7", align 4
  br label %"0"
"0":
  %".10" = load i32, i32* %".7"
  %".11" = icmp slt i32 %".10", 5
  %".12" = zext i1 %".11" to i32
  %".13" = icmp ne i32 %".12", 0
  br i1 %".13", label %"1", label %"2"
"1":
  %".15" = load i32, i32* %".4"
  %".16" = load i32, i32* %".7"
  %".17" = add i32 %".15", %".16"
  store i32 %".17", i32* %".4"
  %".19" = load i32, i32* %".7"
  %".20" = add i32 %".19", 1
  store i32 %".20", i32* %".7"
  br label %"0"
"2":
  ; printf(\"print i: %d\n\",i);// Using i here would cause an error in proper scoping
  %".24" = bitcast [13 x i8]* @"printf_fmt_3" to i8*
  %".25" = load i32, i32* %".7"
  %".26" = call i32 (i8*, ...) @"printf"(i8* %".24", i32 %".25")
  ; printf(\"Sum: %d\n\",sum);// Test variable reuse
  %".28" = bitcast [9 x i8]* @"printf_fmt_4" to i8*
  %".29" = load i32, i32* %".4"
  %".30" = call i32 (i8*, ...) @"printf"(i8* %".28", i32 %".29")
  ; for(inti=10;i>5;i--){printf(\"Countdown: %d\n\",i);}
  %".32" = alloca i32, align 4
  store i32 10, i32* %".32", align 4
  br label %"5"
"5":
  %".35" = load i32, i32* %".32"
  %".36" = icmp sgt i32 %".35", 5
  %".37" = zext i1 %".36" to i32
  %".38" = icmp ne i32 %".37", 0
  br i1 %".38", label %"6", label %"7"
"6":
  %".40" = bitcast [15 x i8]* @"printf_fmt_8" to i8*
  %".41" = load i32, i32* %".32"
  %".42" = call i32 (i8*, ...) @"printf"(i8* %".40", i32 %".41")
  %".43" = load i32, i32* %".32"
  %".44" = sub i32 %".43", 1
  store i32 %".44", i32* %".32"
  br label %"5"
"7":
  ret i32 0
}

@"printf_fmt_3" = global [13 x i8] c"print i: %d\0a\00"
@"printf_fmt_4" = global [9 x i8] c"Sum: %d\0a\00"
@"printf_fmt_8" = global [15 x i8] c"Countdown: %d\0a\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }