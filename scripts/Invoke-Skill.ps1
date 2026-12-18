<#
.SYNOPSIS
PowerShell runner for standalone skill repository seo-search-intent-keyword-mapping.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/seo-search-intent-keyword-mapping'
)

$ErrorActionPreference = 'Stop'
$SkillId = '301'
$SkillSlug = 'seo-search-intent-keyword-mapping'
$RepoUrl = 'https://github.com/vbc-official/seo-search-intent-keyword-mapping.git'

$RequiredInputs = @(
    @{ Field = 'Raw Keyword Dataset'; Detail = 'CSV or table of candidate keywords with monthly search volume, keyword difficulty, CPC, and current ranking URLs if any.' },
    @{ Field = 'Business & Product Context'; Detail = 'Core product offering, target buyer personas, pricing model, and revenue-generating conversion pages.' },
    @{ Field = 'Target Market & Language'; Detail = 'Primary country/locale for SERP inspection (for example, US English, UK English) and device bias (desktop vs. mobile).' },
    @{ Field = 'Existing URL Inventory'; Detail = 'List of live site URLs with primary topics and organic traffic to detect existing overlap or cannibalization.' }
)
$Checklist = @(
    'Cleaned keyword-to-URL mapping spreadsheet with primary keyword, secondary keywords, intent tag, and target template.',
    'Cannibalization resolution log listing overlapping URLs and recommended consolidate/redirect actions.',
    'Prioritized content queue segmented by funnel stage (BOFU transactional/comparison first, then MOFU/TOFU).',
    'Verified SERP format match for every Tier-1 target cluster.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Search Intent Classification and One-Page-One-Intent Keyword Mapping'
            Category = 'SEO, Content & Copywriting'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
