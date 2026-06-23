[CmdletBinding()]
param(
    [string]$Destination = "$env:USERPROFILE\.codex\skills",
    [switch]$Force
)

$ErrorActionPreference = "Stop"

$RepoRoot = Resolve-Path -LiteralPath (Join-Path $PSScriptRoot "..")
$SourceRoot = Join-Path $RepoRoot "skills"
$SkillNames = @(
    "amazon-na-competitor-analysis",
    "amazon-na-product-selection",
    "seller-sprite-handbag-research"
)

if (-not (Test-Path -LiteralPath $SourceRoot)) {
    throw "Cannot find skills folder: $SourceRoot"
}

New-Item -ItemType Directory -Path $Destination -Force | Out-Null

foreach ($SkillName in $SkillNames) {
    $Source = Join-Path $SourceRoot $SkillName
    $Target = Join-Path $Destination $SkillName
    if (-not (Test-Path -LiteralPath $Source)) {
        throw "Missing skill source: $Source"
    }
    if (Test-Path -LiteralPath $Target) {
        if (-not $Force) {
            throw "Skill already exists at $Target. Re-run with -Force to overwrite."
        }
        Remove-Item -LiteralPath $Target -Recurse -Force
    }
    Copy-Item -LiteralPath $Source -Destination $Target -Recurse
    Write-Host "Installed $SkillName -> $Target"
}

Write-Host "Restart Codex to pick up new skills."
