param(
    [Parameter(Mandatory=$true)]
    [string]$FilePath
)

$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot

if (-not (Test-Path -LiteralPath $FilePath)) {
    Write-Host "Python file not found!"
    exit 1
}

$resolvedFile = (Resolve-Path -LiteralPath $FilePath).Path

Push-Location $repoRoot

try {
    Write-Host "Running Python program..."

    & python $resolvedFile

    if ($LASTEXITCODE -ne 0) {
        throw "Python program failed. GitHub push cancelled."
    }

    $relativePath = Resolve-Path -LiteralPath $resolvedFile -Relative

    & git -C $repoRoot add -- $relativePath

    if ($LASTEXITCODE -ne 0) {
        throw "Git add failed."
    }

    & git -C $repoRoot diff --cached --quiet -- $relativePath
    $diffExit = $LASTEXITCODE

    if ($diffExit -eq 0) {
        Write-Host "No new changes to push."
        exit 0
    }

    if ($diffExit -ne 1) {
        throw "Git diff failed."
    }

    $now = Get-Date

    $message = "Basic Programming Question | Date: $($now.ToString('yyyy-MM-dd')) | Time: $($now.ToString('HH:mm:ss'))"

    & git -C $repoRoot commit -m $message -- $relativePath

    if ($LASTEXITCODE -ne 0) {
        throw "Git commit failed."
    }

    & git -C $repoRoot push -u origin HEAD

    if ($LASTEXITCODE -ne 0) {
        throw "GitHub push failed."
    }

    Write-Host "Successfully pushed to GitHub!"
}
catch {
    Write-Host $_
    exit 1
}
finally {
    Pop-Location
}