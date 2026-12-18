<#
.SYNOPSIS
PowerShell runner for standalone skill repository uxd-table-crud-bulk-actions-ux.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/uxd-table-crud-bulk-actions-ux'
)

$ErrorActionPreference = 'Stop'
$SkillId = '298'
$SkillSlug = 'uxd-table-crud-bulk-actions-ux'
$RepoUrl = 'https://github.com/vbc-official/uxd-table-crud-bulk-actions-ux.git'

$RequiredInputs = @(
    @{ Field = 'Row & Column Schema'; Detail = 'Columns, data types (text, currency, status, date, avatar), and typical row volume.' },
    @{ Field = 'CRUD & Bulk Operations'; Detail = 'Supported actions (create, inline edit, drawer edit, bulk status change, export, delete).' },
    @{ Field = 'Pagination / Virtualization'; Detail = 'Server-side pagination vs. infinite scroll vs. virtualized table.' },
    @{ Field = 'Density & Viewport Needs'; Detail = 'Compact vs. comfortable row density and mobile/tablet fallback requirements.' }
)
$Checklist = @(
    'Table anatomy spec (header, sticky columns, alignment, density presets).',
    'Multi-select & contextual bulk-action bar interaction spec.',
    'Inline edit state machine (Idle -> Editing -> Saving -> Error/Saved) with keyboard shortcuts.',
    'Undo toast and bulk-delete confirmation guardrail spec.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Designing Enterprise Tables with Inline Edits, Bulk Actions, and Undo'
            Category = 'UI/UX & Design Systems'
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
