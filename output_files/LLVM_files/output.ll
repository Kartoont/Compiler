; // Functie die het maximum van twee getallen retourneert
; ModuleID = '<string>'
source_filename = "<string>"
target datalayout = "e-m:e-p270:32:32-p271:32:32-p272:64:64-i64:64-f80:128-n8:16:32:64-S128"
target triple = "arm64-apple-darwin24.5.0"

@printf_fmt_3 = private constant [29 x i8] c"Waarde: %d is groter dan %d\0A\00"
@printf_fmt_4 = private constant [44 x i8] c"Waarde: %d is kleiner dan of gelijk aan %d\0A\00"
@printf_fmt_5 = private constant [34 x i8] c"Het resultaat van %d * %d is: %d\0A\00"

declare i32 @printf(i8*, ...) local_unnamed_addr
declare i32 @puts(i8*)

define dso_local i32 @main() local_unnamed_addr {
entry:
  %.18 = call i32 (i8*, ...) @printf(i8* noundef nonnull dereferenceable(1) getelementptr inbounds ([34 x i8], [34 x i8]* @printf_fmt_5, i64 0, i64 0), i32 10, i32 20, i32 200)
  ret i32 0
}
define dso_local i32 @max(i32 %a, i32 %b) local_unnamed_addr {
entry:
  %.8 = icmp sgt i32 %a, %b
  br i1 %.8, label %"0", label %"2"

common.ret:                                       ; preds = %"2", %"0"
  %common.ret.op = phi i32 [ %a, %"0" ], [ %b, %"2" ]
  ret i32 %common.ret.op

"0":                                              ; preds = %entry
  %.15 = call i32 (i8*, ...) @printf(i8* noundef nonnull dereferenceable(1) getelementptr inbounds ([29 x i8], [29 x i8]* @printf_fmt_3, i64 0, i64 0), i32 %a, i32 %b)
  br label %common.ret

"2":                                              ; preds = %entry
  %.21 = call i32 (i8*, ...) @printf(i8* noundef nonnull dereferenceable(1) getelementptr inbounds ([44 x i8], [44 x i8]* @printf_fmt_4, i64 0, i64 0), i32 %a, i32 %b)
  br label %common.ret
}
