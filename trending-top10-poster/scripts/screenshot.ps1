# Edge headless screenshot.
# Usage: pwsh screenshot.ps1 -Html <abs html> -Out <abs png> [-W 1080] [-H 1600] [-Scale 2] [-EdgePath <msedge.exe>]
# NOTE: --user-data-dir is mandatory, otherwise Edge exits silently with no output.
# NOTE: both -Html and -Out must be ABSOLUTE paths (Edge runs in its own working directory).
param(
    [Parameter(Mandatory)][string]$Html,
    [Parameter(Mandatory)][string]$Out,
    [int]$W = 1080,
    [int]$H = 1600,
    [double]$Scale = 2,
    [string]$EdgePath = ''
)

function Resolve-Edge {
    param([string]$Explicit)
    if ($Explicit) {
        if (-not (Test-Path $Explicit)) { throw "msedge.exe not found at -EdgePath: $Explicit" }
        return (Resolve-Path $Explicit).Path
    }
    $candidates = @(
        'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
        'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
        (Join-Path $env:LOCALAPPDATA 'Microsoft\Edge\Application\msedge.exe')
    )
    foreach ($cand in $candidates) {
        if ($cand -and (Test-Path $cand)) { return (Resolve-Path $cand).Path }
    }
    $cmd = Get-Command msedge.exe -ErrorAction SilentlyContinue
    if ($cmd) { return $cmd.Source }
    throw "Microsoft Edge not found. Install Edge or pass -EdgePath <path to msedge.exe>."
}

$edge = Resolve-Edge -Explicit $EdgePath
$src = (Resolve-Path $Html).Path
$outAbs = $Out
if (-not [System.IO.Path]::IsPathRooted($outAbs)) { $outAbs = Join-Path (Get-Location).Path $outAbs }
$outDir = Split-Path -Parent $outAbs
if ($outDir -and -not (Test-Path $outDir)) { New-Item -ItemType Directory -Path $outDir | Out-Null }
# unique profile dir per run: sharing one --user-data-dir makes later launches attach to the
# already-running instance and exit without writing a screenshot.
$udd = Join-Path $env:TEMP ("edge-headless-poster-" + [System.Guid]::NewGuid().ToString('N').Substring(0, 8))
& $edge --headless=new --disable-gpu --user-data-dir="$udd" --force-device-scale-factor=$Scale `
    --window-size=$W,$H --screenshot="$outAbs" "file:///$($src -replace '\\','/')" 2>$null

# Edge returns immediately and its child process writes the PNG slightly later, so poll for the
# file instead of a fixed sleep; never delete the profile dir before the write settles.
$deadline = (Get-Date).AddSeconds(45)
$lastSize = -1
$stable = 0
while ((Get-Date) -lt $deadline) {
    if (Test-Path $outAbs) {
        $sz = (Get-Item $outAbs).Length
        if ($sz -gt 0) {
            if ($sz -eq $lastSize) { $stable++ } else { $stable = 0; $lastSize = $sz }
            if ($stable -ge 2) { break }
        }
    }
    Start-Sleep -Milliseconds 250
}
if (Test-Path $udd) { Remove-Item -Recurse -Force $udd -ErrorAction SilentlyContinue }
if (-not (Test-Path $outAbs)) { throw "screenshot missing: $outAbs" }
Add-Type -AssemblyName System.Drawing
$img = [System.Drawing.Image]::FromFile((Resolve-Path $outAbs).Path)
Write-Output ("{0} | {1}x{2}" -f $outAbs, $img.Width, $img.Height)
$img.Dispose()
