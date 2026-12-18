# Export all Lecture & Practical PPTXs across all 6 subjects to Slides_PDF via PowerPoint COM
param(
    [string[]]$Subjects = @(
        "Computer_Network",
        "Operating_System",
        "DBMS",
        "DS",
        "SECE4221_Artificial_Intelligence",
        "SEML4212_Neural_Networks_and_Deep_Learning"
    )
)
$ErrorActionPreference = "Stop"
$pptxs = @()
foreach ($s in $Subjects) {
    $base = Join-Path "f:\PDF Maker\output" $s
    $pptxs += Get-ChildItem -Path $base -Filter "*.pptx" -Recurse | Where-Object { $_.Directory.Name -eq "Slides" } | Sort-Object FullName
}

if ($pptxs.Count -eq 0) {
    Write-Error "No PPTX files found across the specified subject Slides folders!"
    exit 1
}

Write-Host ("Starting PowerPoint COM export for " + $pptxs.Count + " PPTXs across " + ($Subjects -join ", ") + "...")
$pptApp = New-Object -ComObject PowerPoint.Application
$count = 0
try {
    foreach ($f in $pptxs) {
        $pdfDir = Join-Path $f.Directory.Parent.FullName "Slides_PDF"
        if (!(Test-Path $pdfDir)) { New-Item -ItemType Directory -Path $pdfDir | Out-Null }
        $pdfPath = Join-Path $pdfDir ($f.BaseName + ".pdf")
        $pres = $pptApp.Presentations.Open($f.FullName, $true, $true, $false)
        try {
            $pres.SaveAs($pdfPath, 32)
            $count++
            Write-Host "[$count/$($pptxs.Count)] Exported -> $pdfPath"
        } finally {
            $pres.Close()
        }
    }
} finally {
    $pptApp.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($pptApp) | Out-Null
}
Write-Host ("Total PDFs exported cleanly across all subjects: " + $count)
