; // Functie die het maximum van twee getallen retourneert
; ModuleID = '<string>'
source_filename = "<string>"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"
target triple = "arm64-apple-darwin24.5.0"

@scanf_fmt_3 = private constant [6 x i8] c"%d %d\00"
@printf_fmt_4 = private constant [20 x i8] c"Het maximum is: %d\0A\00"

declare i32 @printf(i8*, ...) local_unnamed_addr

declare i32 @scanf(i8*, ...) local_unnamed_addr

define dso_local i32 @main() local_unnamed_addr {
entry:
  %.2 = alloca i32, align 4
  store i32 10, i32* %.2, align 4
  %.5 = alloca i32, align 4
  store i32 20, i32* %.5, align 4
  %.9 = call i32 (i8*, ...) @scanf(i8* getelementptr inbounds ([6 x i8], [6 x i8]* @scanf_fmt_3, i64 0, i64 0), i32* nonnull %.2, i32* nonnull %.5)
  %.12 = load i32, i32* %.2, align 4
  %.13 = load i32, i32* %.5, align 4
  %.14 = call i32 @max(i32 %.12, i32 %.13)
  %.19 = call i32 (i8*, ...) @printf(i8* noundef nonnull dereferenceable(1) getelementptr inbounds ([20 x i8], [20 x i8]* @printf_fmt_4, i64 0, i64 0), i32 %.14)
  ret i32 0
}
define dso_local i32 @max(i32 %a, i32 %b) local_unnamed_addr {
entry:
  %0 = call i32 @llvm.smax.i32(i32 %a, i32 %b)
  ret i32 %0
}
