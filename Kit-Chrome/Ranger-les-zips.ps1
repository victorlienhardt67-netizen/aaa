# Range les zips Lynae : decompresse chaque zip dans Videos\, cree les copies des doublons.
$ErrorActionPreference = "Stop"
$base   = Split-Path -Parent $MyInvocation.MyCommand.Path
$videos = Join-Path $base "Videos"
$done   = Join-Path $base "Zips-ranges"
New-Item -ItemType Directory -Force -Path $videos, $done | Out-Null

$copies = @{
  "004_FR-0004" = @("091_FR-0091")
  "032_FR-0032" = @("080_FR-0080")
  "054_FR-0054" = @("110_FR-0589")
  "063_FR-0063" = @("068_FR-0068")
  "105_FR-0509" = @("126_FR-0801", "131_FR-0941")
  "107_FR-0540" = @("117_FR-0670")
}

$n = 0
Get-ChildItem -Path $base -Filter *.zip -File | ForEach-Object {
  try {
    Expand-Archive -LiteralPath $_.FullName -DestinationPath $videos -Force
    Move-Item -LiteralPath $_.FullName -Destination (Join-Path $done $_.Name) -Force
    $n++
    Write-Host "OK      $($_.Name)"
  } catch {
    Write-Host "ERREUR  $($_.Name) : $($_.Exception.Message)" -ForegroundColor Red
  }
}

foreach ($src in $copies.Keys) {
  $srcDir = Join-Path $videos $src
  if (-not (Test-Path $srcDir)) { continue }
  foreach ($dst in $copies[$src]) {
    $dstDir = Join-Path $videos $dst
    if (Test-Path $dstDir) { Remove-Item -LiteralPath $dstDir -Recurse -Force }
    Copy-Item -LiteralPath $srcDir -Destination $dstDir -Recurse
    Get-ChildItem -LiteralPath $dstDir -Recurse -File | Where-Object { $_.Name -like "*$src*" } |
      ForEach-Object { Rename-Item -LiteralPath $_.FullName -NewName ($_.Name.Replace($src, $dst)) }
    Write-Host "COPIE   $src -> $dst"
  }
}

Write-Host ""
Write-Host "$n zip(s) ranges. Videos pretes dans : $videos"
Get-ChildItem -Path $videos -Directory | Sort-Object Name | ForEach-Object {
  $langs = (Get-ChildItem -LiteralPath $_.FullName -Directory | Select-Object -ExpandProperty Name) -join " "
  Write-Host ("  {0,-14} {1}" -f $_.Name, $langs)
}
