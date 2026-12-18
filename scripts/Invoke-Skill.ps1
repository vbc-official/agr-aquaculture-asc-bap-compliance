<#
.SYNOPSIS
PowerShell runner for standalone skill repository agr-aquaculture-asc-bap-compliance.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/agr-aquaculture-asc-bap-compliance'
)

$ErrorActionPreference = 'Stop'
$SkillId = '388'
$SkillSlug = 'agr-aquaculture-asc-bap-compliance'
$RepoUrl = 'https://github.com/vbc-official/agr-aquaculture-asc-bap-compliance.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin vùng nuôi & pháp lý'; Detail = 'Giấy chứng nhận quyền sử dụng đất/mặt nước, Giấy xác nhận đăng ký nuôi trồng thủy sản (đối tượng chủ lực), đánh giá tác động môi trường (ĐTM/Giấy phép MT).' },
    @{ Field = 'Hồ sơ con giống & thức ăn'; Detail = 'Chứng từ kiểm dịch giống, thông tin nguồn gốc thức ăn (chứng nhận bền vững đối với bột cá/dầu cá, FCR).' },
    @{ Field = 'Nhật ký ao nuôi & quan trắc nước'; Detail = 'Số liệu theo dõi pH, DO, độ mặn, NH3/NO2, lượng thức ăn hàng ngày và nhật ký sử dụng chế phẩm sinh học.' },
    @{ Field = 'Hồ sơ lao động & cộng đồng'; Detail = 'Hợp đồng lao động, bảng lương, độ tuổi lao động, bảo hiểm, hồ sơ tham vấn cộng đồng xung quanh vùng nuôi.' }
)
$Checklist = @(
    'Bảng tự đánh giá tuân thủ 7 nguyên tắc ASC hoặc tiêu chuẩn BAP Farm Standard',
    'Sơ đồ quy hoạch ao nuôi - ao lắng - ao xử lý bùn/nước thải đạt chuẩn xả thải',
    'Bộ mẫu Nhật ký ao nuôi, theo dõi FCR, quan trắc nước và kiểm soát kháng sinh',
    'Checklist hồ sơ nhân sự, an toàn lao động và biên bản tham vấn cộng đồng'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Tuân thủ tiêu chuẩn nuôi trồng thủy sản bền vững ASC / BAP'
            Category = 'Nông nghiệp, OCOP, HTX & ESG Xanh'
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
