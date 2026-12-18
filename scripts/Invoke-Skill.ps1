<#
.SYNOPSIS
PowerShell runner for standalone skill repository ceo-competitive-moat-porter5.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ceo-competitive-moat-porter5'
)

$ErrorActionPreference = 'Stop'
$SkillId = '486'
$SkillSlug = 'ceo-competitive-moat-porter5'
$RepoUrl = 'https://github.com/vbc-official/ceo-competitive-moat-porter5.git'

$RequiredInputs = @(
    @{ Field = 'Dữ liệu đối thủ cạnh tranh chính'; Detail = 'Top 3-5 đối thủ trực tiếp, thị phần ước tính, chiến lược giá và điểm mạnh/yếu.' },
    @{ Field = 'Cơ cấu khách hàng & Nhà cung cấp'; Detail = 'Mức độ tập trung của người mua, nhà cung cấp độc quyền và chi phí chuyển đổi.' },
    @{ Field = 'Báo cáo biên lợi nhuận ngành'; Detail = 'Biên lợi nhuận gộp, biên ròng của doanh nghiệp so với trung bình ngành.' },
    @{ Field = 'Tài sản vô hình & Lợi thế hiện có'; Detail = 'Bằng sáng chế, dữ liệu độc quyền, mạng lưới phân phối, thương hiệu hoặc hợp đồng dài hạn.' }
)
$Checklist = @(
    'Báo cáo chấm điểm 5 áp lực cạnh tranh Porter kèm phân tích chi tiết.',
    'Bản đồ đánh giá hiện trạng Con hào kinh tế (Moat Audit) theo 5 trụ cột.',
    'Kế hoạch hành động 12-24 tháng nhằm xây dựng và đào sâu 1-2 Moat chủ lực.',
    'Bộ chỉ số theo dõi sức khỏe lợi thế cạnh tranh (NRR, Price Premium, Market Share).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Phân tích 5 áp lực cạnh tranh Porter và xây dựng lợi thế bền vững (Moat)'
            Category = 'Chiến lược CEO, Quản trị & Khởi nghiệp'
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
