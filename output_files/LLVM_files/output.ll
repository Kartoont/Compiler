; ModuleID = "test_files/parser_tests/test.c"
target triple = "x86_64-pc-windows-msvc"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"

define dso_local i32 @"main"() noinline nounwind optnone uwtable
{
entry:
  ; intx=4;
  %".3" = alloca i32, align 4
  store i32 4, i32* %".3", align 4
  ; inty=5;
  %".6" = alloca i32, align 4
  store i32 5, i32* %".6", align 4
  ; constint*ptr=&x;
  %".9" = alloca i32*, align 8
  store i32* %".3", i32** %".9", align 8
  ; ptr++;
  %".12" = load i32*, i32** %".9"
  %".13" = getelementptr i32, i32* %".12", i32 1
  store i32* %".13", i32** %".9"
  ; ptr--;
  %".16" = load i32*, i32** %".9"
  %".17" = getelementptr i32, i32* %".16", i32 -1
  store i32* %".17", i32** %".9"
  ; intis_x=(ptr==&x);
  %".20" = alloca i32, align 4
  %".21" = load i32*, i32** %".9"
  %".22" = icmp eq i32* %".21", %".3"
  %".23" = zext i1 %".22" to i32
  store i32 %".23", i32* %".20", align 4
  ; intis_y=(ptr==&y);
  %".26" = alloca i32, align 4
  %".27" = load i32*, i32** %".9"
  %".28" = icmp eq i32* %".27", %".6"
  %".29" = zext i1 %".28" to i32
  store i32 %".29", i32* %".26", align 4
  ; is_y=(&x!=ptr);
  %".32" = load i32*, i32** %".9"
  %".33" = icmp ne i32* %".3", %".32"
  %".34" = zext i1 %".33" to i32
  store i32 %".34", i32* %".26"
  ; float*ptr2=0;
  %".37" = alloca float*, align 8
  store float* null, float** %".37", align 8
  ; ptr2>=ptr;
  %".40" = load float*, float** %".37"
  %".41" = load i32*, i32** %".9"
  %".42" = bitcast float* %".40" to i8*
  %".43" = bitcast i32* %".41" to i8*
  %".44" = icmp sge i8* %".42", %".43"
  %".45" = zext i1 %".44" to i32
  ; ptr2<=ptr;
  %".47" = load float*, float** %".37"
  %".48" = load i32*, i32** %".9"
  %".49" = bitcast float* %".47" to i8*
  %".50" = bitcast i32* %".48" to i8*
  %".51" = icmp sle i8* %".49", %".50"
  %".52" = zext i1 %".51" to i32
  ; ptr>&x;
  %".54" = load i32*, i32** %".9"
  %".55" = icmp sgt i32* %".54", %".3"
  %".56" = zext i1 %".55" to i32
  ; ptr<32;//HIER GAAT HET OVER
  %".58" = load i32*, i32** %".9"
  %".59" = bitcast i32 32 to i32*
  %".60" = icmp slt i32* %".58", %".59"
  %".61" = zext i1 %".60" to i32
  ; intnum_skip_elements=4;
  %".63" = alloca i32, align 4
  store i32 4, i32* %".63", align 4
  ; ptr=ptr+4*num_skip_elements;
  %".66" = load i32*, i32** %".9"
  %".67" = load i32, i32* %".63"
  %".68" = mul i32 4, %".67"
  %".69" = getelementptr i32, i32* %".66", i32 %".68"
  store i32* %".69", i32** %".9"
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