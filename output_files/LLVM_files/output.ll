; ModuleID = "./test_files/parser_tests/test.c"
target triple = "arm64-apple-darwin24.5.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

declare i32 @"printf"(i8* %".1", ...)

declare i32 @"scanf"(i8* %".1", ...)

define dso_local i32 @"main"()
{
entry:
  %".2" = alloca [10 x i8], align 1
  ; chars[10]=\"stringhe\";
  %".3" = getelementptr [10 x i8], [10 x i8]* %".2", i32 0, i32 0
  store i8 115, i8* %".3"
  %".5" = getelementptr [10 x i8], [10 x i8]* %".2", i32 0, i32 1
  store i8 116, i8* %".5"
  %".7" = getelementptr [10 x i8], [10 x i8]* %".2", i32 0, i32 2
  store i8 114, i8* %".7"
  %".9" = getelementptr [10 x i8], [10 x i8]* %".2", i32 0, i32 3
  store i8 105, i8* %".9"
  %".11" = getelementptr [10 x i8], [10 x i8]* %".2", i32 0, i32 4
  store i8 110, i8* %".11"
  %".13" = getelementptr [10 x i8], [10 x i8]* %".2", i32 0, i32 5
  store i8 103, i8* %".13"
  %".15" = getelementptr [10 x i8], [10 x i8]* %".2", i32 0, i32 6
  store i8 104, i8* %".15"
  %".17" = getelementptr [10 x i8], [10 x i8]* %".2", i32 0, i32 7
  store i8 101, i8* %".17"
  %".19" = getelementptr [10 x i8], [10 x i8]* %".2", i32 0, i32 8
  store i8 0, i8* %".19"
  %".22" = getelementptr [10 x i8], [10 x i8]* %".2", i32 0, i32 0
  ; s[0]='a';
  store i8 97, i8* %".22"
  %".25" = getelementptr [10 x i8], [10 x i8]* %".2", i32 0, i32 1
  ; s[1]=101;
  store i8 101, i8* %".25"
  %".28" = bitcast [3 x i8]* @"printf_fmt_0" to i8*
  ; printf(\"%s\",s);
  %".29" = getelementptr inbounds [10 x i8], [10 x i8]* %".2", i32 0, i32 0
  %".30" = call i32 (i8*, ...) @"printf"(i8* %".28", i8* %".29")
  %".32" = alloca i8*, align 8
  ; char*str=\"string he\";
  %".33" = bitcast [10 x i8]* @"str_0" to i8*
  store i8* %".33", i8** %".32", align 8
  %".36" = bitcast [3 x i8]* @"printf_fmt_1" to i8*
  ; printf(\"%s\",str);
  %".37" = load i8*, i8** %".32"
  %".38" = call i32 (i8*, ...) @"printf"(i8* %".36", i8* %".37")
  ret i32 0
  ; return0;
}

@"printf_fmt_0" = private constant [3 x i8] c"%s\00"
@"str_0" = private constant [10 x i8] c"string he\00"
@"printf_fmt_1" = private constant [3 x i8] c"%s\00"
!llvm.module.flags = !{ !0, !1, !2, !3, !4 }
!llvm.ident = !{ !5 }
!0 = !{ i32 1, !"wchar_size", i32 4 }
!1 = !{ i32 7, !"PIC Level", i32 2 }
!2 = !{ i32 7, !"PIE Level", i32 2 }
!3 = !{ i32 7, !"uwtable", i32 1 }
!4 = !{ i32 7, !"frame-pointer", i32 2 }
!5 = !{ !"Ubuntu clang version 14.0.0-1ubuntu1" }