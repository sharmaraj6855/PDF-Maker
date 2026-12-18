$ErrorActionPreference = "Stop"
$files = @(
    "f:\PDF Maker\output\Computer_Network\Lecture\Slides\MOD-05 - Network Layer - Slides.pptx",
    "f:\PDF Maker\output\DBMS\Lecture\Slides\MOD-04 - SQL Concepts - II - Slides.pptx",
    "f:\PDF Maker\output\DBMS\Lecture\Slides\MOD-07 - Transaction Management - Slides.pptx",
    "f:\PDF Maker\output\DS\Lecture\Slides\MOD-01 - Introduction to Data Structures - Slides.pptx",
    "f:\PDF Maker\output\DS\Lecture\Slides\MOD-02 - Arrays and Strings - Slides.pptx",
    "f:\PDF Maker\output\DS\Lecture\Slides\MOD-03 - Searching and Sorting Algorithms - Slides.pptx",
    "f:\PDF Maker\output\DS\Lecture\Slides\MOD-07 - Trees and Graphs - Slides.pptx",
    "f:\PDF Maker\output\DS\Lecture\Slides\MOD-08 - Symbol Table and Hashing - Slides.pptx",
    "f:\PDF Maker\output\DS\Lecture\Slides\MOD-09 - Multiway and Balanced Search Trees - Slides.pptx"
)
$pptApp = New-Object -ComObject PowerPoint.Application
try {
    foreach ($p in $files) {
        $f = Get-Item $p
        $pdfDir = Join-Path $f.Directory.Parent.FullName "Slides_PDF"
        $pdfPath = Join-Path $pdfDir ($f.BaseName + ".pdf")
        $pres = $pptApp.Presentations.Open($f.FullName, $true, $true, $false)
        try {
            $pres.SaveAs($pdfPath, 32)
            Write-Host "Exported -> $pdfPath"
        } finally {
            $pres.Close()
        }
    }
} finally {
    $pptApp.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($pptApp) | Out-Null
}
