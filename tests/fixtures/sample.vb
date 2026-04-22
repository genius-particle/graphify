Imports System
Imports System.Collections.Generic

Public Module Program
    Public Sub Main()
        Dim values As New List(Of Integer)()
        values.Add(Compute(3))
        Console.WriteLine(values(0))
    End Sub

    Public Function Compute(x As Integer) As Integer
        Return Helper(x)
    End Function

    Private Function Helper(y As Integer) As Integer
        Return y + 1
    End Function
End Module
