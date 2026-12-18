# Export all SECE2240 Computer Networks Lecture & Practical PPTXs to Slides_PDF via PowerPoint COM
$ErrorActionPreference = "Stop"
$base = "f:\PDF Maker\output\Computer_Network"
$pptxs = Get-ChildItem -Path $base -Filter "*.pptx" -Recurse | Where-Object { $_.Directory.Name -eq "Slides" } | Sort-Object FullName

if ($pptxs.Count -eq 0) {
    Write-Error "No PPTX files found under $base\*\Slides"
    exit 1
}

$pptApp = New-Object -ComObject PowerPoint.Application
try {
    foreach ($f in $pptxs) {
        $pdfDir = Join-Path $f.Directory.Parent.FullName "Slides_PDF"
        if (!(Test-Path $pdfDir)) { New-Item -ItemType Directory -Path $pdfDir | Out-Null }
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
Write-Host ("Total CN PDFs exported: " + $pptxs.Count)
