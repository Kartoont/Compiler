; ModuleID = "test_files/parser_tests/test_set_1/test_file_53.c"
target triple = "x86_64-unknown-linux-gnu"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; // line 1
  ; charc='\n';
  %".4" = alloca i8, align 1
  store i8 10, i8* %".4", align 1
  ; floatf=33.1;// another line
  %".7" = alloca float, align 4
  store float 0x40408cccc0000000, float* %".7", align 4
  ; /////// some documentation
  ; /////////////////////////////////////
  ; // abcdef 123 //////////
  ; floatfinal_line=33.99895;
  %".13" = alloca float, align 4
  store float 0x4040ffdda0000000, float* %".13", align 4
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