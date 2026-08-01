# ROP-SIGHT Dataset Download Script (PowerShell)
# Run from: ROP-SIGHT\scripts\
#
# Usage:
#   .\download_datasets.ps1              # Interactive menu
#   .\download_datasets.ps1 -Dataset ridirp
#   .\download_datasets.ps1 -VerifyOnly

param(
    [ValidateSet("ridirp", "farfum", "hvdropdb", "all")]
    [string]$Dataset = "",
    [switch]$VerifyOnly
)

$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$Scripts = Join-Path $Root "scripts"
$Datasets = Join-Path $Root "Datasets"

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  ROP-SIGHT Dataset Downloader" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Project root: $Root"
Write-Host ""

function Test-KaggleCLI {
    return [bool](Get-Command kaggle -ErrorAction SilentlyContinue)
}

function Get-ImageCount {
    param([string]$Path)
    if (-not (Test-Path $Path)) { return 0 }
    $exts = @("*.jpg", "*.jpeg", "*.png", "*.tif", "*.tiff", "*.bmp")
    $count = 0
    foreach ($ext in $exts) {
        $count += (Get-ChildItem -Path $Path -Recurse -Filter $ext -ErrorAction SilentlyContinue | Measure-Object).Count
    }
    return $count
}

function Download-RIDIRP {
    $dest = Join-Path $Datasets "RIDIRP"
    New-Item -ItemType Directory -Force -Path $dest | Out-Null

    Write-Host "[RIDIRP] Target: $dest (~2.4 GB)" -ForegroundColor Yellow

    if (Test-KaggleCLI) {
        Write-Host "[RIDIRP] Using Kaggle CLI..." -ForegroundColor Green
        Write-Host "  Requires: kaggle.json in $env:USERPROFILE\.kaggle\"
        kaggle datasets download -d jananowakova/retinal-image-dataset-of-infants-and-rop -p $dest --unzip
        if ($LASTEXITCODE -eq 0) {
            Write-Host "[RIDIRP] Download complete." -ForegroundColor Green
            return
        }
    }

    Write-Host "[RIDIRP] Kaggle CLI unavailable or failed. Manual options:" -ForegroundColor Yellow
    Write-Host "  1. Kaggle: https://www.kaggle.com/datasets/jananowakova/retinal-image-dataset-of-infants-and-rop"
    Write-Host "  2. Figshare: https://springernature.figshare.com/collections/Retinal_Image_Dataset_of_Infants_and_Retinopathy_of_Prematurity_2/6626162"
    Write-Host "  Extract to: $dest"
}

function Download-FARFUM {
    $dest = Join-Path $Datasets "FARFUM"
    New-Item -ItemType Directory -Force -Path $dest | Out-Null
    Write-Host "[FARFUM-RoP] Manual download required (~400 MB)" -ForegroundColor Yellow
    Write-Host "  URL: https://figshare.com/collections/_/6721269"
    Write-Host "  Extract to: $dest"
}

function Download-HVDROPDB {
    $dest = Join-Path $Datasets "HVDROPDB"
    New-Item -ItemType Directory -Force -Path $dest | Out-Null
    Write-Host "[HVDROPDB] Manual download required (~200 MB)" -ForegroundColor Yellow
    Write-Host "  URL: https://doi.org/10.17632/xw5xc7xrmp.3"
    Write-Host "  Extract to: $dest"
}

function Verify-Datasets {
    Write-Host ""
    Write-Host "=== Verification ===" -ForegroundColor Cyan
    $checks = @(
        @{ Name = "RIDIRP"; Path = Join-Path $Datasets "RIDIRP"; Expected = 6004 },
        @{ Name = "FARFUM-RoP"; Path = Join-Path $Datasets "FARFUM"; Expected = 1533 },
        @{ Name = "HVDROPDB"; Path = Join-Path $Datasets "HVDROPDB"; Expected = 100 }
    )
    foreach ($c in $checks) {
        $count = Get-ImageCount -Path $c.Path
        $pct = if ($c.Expected -gt 0) { [math]::Round(100 * $count / $c.Expected, 1) } else { 0 }
        $color = if ($count -ge $c.Expected * 0.9) { "Green" } else { "Yellow" }
        Write-Host "  $($c.Name): $count / $($c.Expected) images ($pct%)" -ForegroundColor $color
    }
}

if ($VerifyOnly) {
    Verify-Datasets
    exit 0
}

if ($Dataset -eq "" -or $Dataset -eq "all") {
    Download-RIDIRP
    Download-FARFUM
    Download-HVDROPDB
} else {
    switch ($Dataset) {
        "ridirp" { Download-RIDIRP }
        "farfum" { Download-FARFUM }
        "hvdropdb" { Download-HVDROPDB }
    }
}

# Run Python verifier if available
$pyScript = Join-Path $Scripts "download_datasets.py"
if (Test-Path $pyScript) {
    python $pyScript --verify 2>$null
}

Verify-Datasets

Write-Host ""
Write-Host "Next: python scripts/inspect_ridirp_labels.py (after RIDIRP download)" -ForegroundColor Cyan
