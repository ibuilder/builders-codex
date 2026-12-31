' overdue - an Excel macro. Paints late rows red and tells you how many
' The sheet has: A number, B question, C due date, D answered date. Row 1 is headings
Sub PaintOverdue()
    Dim r As Long, late As Long
    For r = 2 To ActiveSheet.Cells(ActiveSheet.Rows.Count, 1).End(xlUp).Row
        If ActiveSheet.Cells(r, 4).Value = "" And ActiveSheet.Cells(r, 3).Value < Date Then
            ActiveSheet.Range(ActiveSheet.Cells(r, 1), ActiveSheet.Cells(r, 4)).Interior.Color = RGB(248, 200, 195)
            late = late + 1
        Else
            ActiveSheet.Range(ActiveSheet.Cells(r, 1), ActiveSheet.Cells(r, 4)).Interior.Pattern = xlNone
        End If
    Next r
    ActiveSheet.Range("F1").Value = late & " late"
End Sub
