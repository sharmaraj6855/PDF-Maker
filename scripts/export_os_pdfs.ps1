$ErrorActionPreference = "Stop"
$pp = New-Object -ComObject PowerPoint.Application
$files = Get-ChildItem "f:\PDF Maker\output\Operating_System" -Recurse -Filter "*.pptx" | Where-Object { $_.Directory.Name -eq "Slides" }
$count = 0
foreach ($f in $files) {
    $pdfDir = Join-Path $f.Directory.Parent.FullName "Slides_PDF"
    if (-not (Test-Path $pdfDir)) { New-Item -ItemType Directory -Path $pdfDir -Force | Out-Null }
    $outPdf = Join-Path $pdfDir ($f.BaseName + ".pdf")
    $pres = $pp.Presentations.Open($f.FullName, $true, $false, $false)
    $pres.SaveAs($outPdf, 32)
    $pres.Close()
    $count++
    Write-Output "Exported ($count): $outPdf"
}
$pp.Quit()
[System.Runtime.Interopservices.Marshal]::ReleaseComObject($pp) | Out-Null
Write-Output "Total exported: $count"
