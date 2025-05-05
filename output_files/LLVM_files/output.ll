; ModuleID = "./test_files/parser_tests/test.c"
target triple = "arm64-apple-darwin24.4.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca {i32}, align 4
  %"d.st" = getelementptr {i32}, {i32}* %".2", i32 0, i32 0
  %"d.st.load" = load i32, i32* %"d.st"
  store i32 1, i32* %"d.st"
  %".4" = bitcast [11 x i8]* @"printf_fmt_0" to i8*
  %"d.st.1" = getelementptr {i32}, {i32}* %".2", i32 0, i32 0
  %"d.st.load.1" = load i32, i32* %"d.st.1"
  %".5" = call i32 (i8*, ...) @"printf"(i8* %".4", i32* %"d.st.1")
  ret i32 1
}

@"printf_fmt_0" = private constant [11 x i8] c"State: %d\0a\00"
@"Device" = internal global {i32} {i32 0}
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }