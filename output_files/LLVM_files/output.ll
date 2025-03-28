; ModuleID = "test_files/parser_tests/test_set_1/test_file_22.c"
target triple = "arm64-apple-darwin24.3.0"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; intinteger=5;
  %".3" = alloca i32, align 4
  store i32 5, i32* %".3", align 4
  ; int*int_ptr=&integer;
  %".6" = alloca i32*, align 8
  store i32* %".3", i32** %".6", align 8
  ; int**ptr_ptr=&int_ptr;
  %".9" = alloca i32**, align 8
  store i32** %".6", i32*** %".9", align 8
  ; int**another_pointer=ptr_ptr;
  %".12" = alloca i32**, align 8
  %".13" = load i32**, i32*** %".9"
  store i32** %".13", i32*** %".12", align 8
  ; intz=integer+5;
  %".16" = alloca i32, align 4
  %".17" = load i32, i32* %".3"
  %".18" = add i32 %".17", 5
  store i32 %".18", i32* %".16", align 4
  ; int_ptr=&z;
  store i32* %".16", i32** %".6"
  ; int*pointer=&z;
  %".23" = alloca i32*, align 8
  store i32* %".16", i32** %".23", align 8
  ; intx=*pointer;
  %".26" = alloca i32, align 4
  %".27" = load i32*, i32** %".23"
  %".28" = load i32, i32* %".27"
  store i32 %".28", i32* %".26", align 4
  ; int**x_ptr=&int_ptr;
  %".31" = alloca i32**, align 8
  store i32** %".6", i32*** %".31", align 8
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