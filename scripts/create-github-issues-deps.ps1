# CS826 Group 10 — timeline issues with assignees + GitHub "blocked by" links
$ErrorActionPreference = "Stop"
$Repo = "ramu1021/CS826_Deep_Learning_Theory_and_Practice_Project"
$root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location $root

# GitHub usernames (collaborators)
$J = "ramu1021"              # Jaswanth Ram Sai Lanka
$A = "Ashwini-190"           # Ashwini Balasubramanian
$P = "pranesh112"            # Pranesh Mohan
$K = "16-karishma"           # Karishma RAMESH
$G = "Agaran14"              # AGARAMUTHALVAN PUVANASIGAMANI
$Y = "jayasuriya12"          # Jayasuriya Asirvatham
$All = @($J, $A, $P, $K, $G, $Y)

function Ensure-Labels {
  @("timeline", "gate", "day-1", "day-2", "day-3", "day-7", "day-8", "day-9", "day-10", "squad-data", "squad-model", "squad-eval") | ForEach-Object {
    gh label create $_ --repo $Repo --description "CS826 Group 10" 2>$null
  }
}

function Get-IssueNodeId($number) {
  $q = @"
query { repository(owner: "ramu1021", name: "CS826_Deep_Learning_Theory_and_Practice_Project") {
  issue(number: $number) { id }
}}
"@
  $j = gh api graphql -f query=$q | ConvertFrom-Json
  return $j.data.repository.issue.id
}

function Add-BlockedBy($blockedNumber, $blockingNumber) {
  if ($blockedNumber -eq $blockingNumber) { return }
  $blockedId = Get-IssueNodeId $blockedNumber
  $blockingId = Get-IssueNodeId $blockingNumber
  $m = @"
mutation { addBlockedBy(input: { issueId: "$blockedId", blockingIssueId: "$blockingId" }) {
  clientMutationId
}}
"@
  gh api graphql -f query=$m | Out-Null
}

function New-TaskIssue($title, $body, $assignees, $labels) {
  $labelArg = ($labels -join ",")
  $cmd = @("issue", "create", "--repo", $Repo, "--title", $title, "--body", $body, "--label", $labelArg)
  foreach ($as in $assignees) { $cmd += @("--assignee", $as) }
  $out = gh @cmd 2>&1 | Out-String
  if ($out -match "issues/(\d+)") { return [int]$Matches[1] }
  throw "Could not parse issue number from: $out"
}

Ensure-Labels

$dep = @{}  # number -> title for footer links

function Body($text, $blockedByNumbers) {
  $footer = "`n---`n"
  if ($blockedByNumbers.Count -gt 0) {
    $footer += "**Blocked by (finish these first):** " + (($blockedByNumbers | ForEach-Object { "#$_" }) -join ", ") + "`n"
  }
  $footer += "`nDocs: README.md · CONTRIBUTING.md · docs/CHECKLISTS.md"
  return $text + $footer
}

Write-Host "Creating timeline tasks..."

# D1
$n = New-TaskIssue "[D1] Data manifest v0.1 (trio together)" (Body @"
## Do together: Jaswanth + Ashwini + Pranesh

Simple checklist:
- [ ] Agree train/val/test split and patch size
- [ ] DIV2K license in docs/CHECKLISTS.md (Ashwini)
- [ ] Corruption seeds written down
- [ ] manifest v0.1 in src/data/manifests/
- [ ] Check: low-light + blur NOT in train/val lists
"@ @()) @($J, $A, $P) @("timeline", "day-1", "squad-data")
$dep["D1_DATA"] = $n
Write-Host "#$n D1 data"

$n = New-TaskIssue "[D1] Eval stub: PSNR/SSIM plan" (Body @"
## AGARAMUTHALVAN + Jayasuriya

- [ ] Branch eval/metrics
- [ ] Agree one function all models will call later
"@ @()) @($G, $Y) @("timeline", "day-1", "squad-eval")
$dep["D1_EVAL"] = $n

$n = New-TaskIssue "[D1] Autoencoder stub (pair)" (Body @"
## Pranesh + Jayasuriya — branch model/autoencoder

- [ ] Forward pass on tiny batch from v0.1
"@ @($dep["D1_DATA"])) @($P, $Y) @("timeline", "day-1", "squad-model")
$dep["D1_AE"] = $n
Add-BlockedBy $n $dep["D1_DATA"]

$n = New-TaskIssue "[D1] DnCNN stub (pair)" (Body @"
## Karishma + AGARAMUTHALVAN — branch model/dncnn
- [ ] Forward pass stub
"@ @($dep["D1_DATA"])) @($K, $G) @("timeline", "day-1", "squad-model")
$dep["D1_DNCNN"] = $n
Add-BlockedBy $n $dep["D1_DATA"]

$n = New-TaskIssue "[D1] U-Net stub (pair)" (Body @"
## Jaswanth + Karishma — branch model/unet
- [ ] Forward pass stub
"@ @($dep["D1_DATA"])) @($J, $K) @("timeline", "day-1", "squad-model")
$dep["D1_UNET"] = $n
Add-BlockedBy $n $dep["D1_DATA"]

$n = New-TaskIssue "[D1] MPRNet-lite stub (pair)" (Body @"
## Jaswanth + Pranesh — branch model/mprnet-lite
- [ ] Forward pass stub
"@ @($dep["D1_DATA"])) @($J, $P) @("timeline", "day-1", "squad-model")
$dep["D1_MPR"] = $n
Add-BlockedBy $n $dep["D1_DATA"]

$n = New-TaskIssue "[D1] Restormer-lite stub (pair)" (Body @"
## Pranesh + Ashwini — branch model/restormer-lite
- [ ] Forward pass stub
"@ @($dep["D1_DATA"])) @($P, $A) @("timeline", "day-1", "squad-model")
$dep["D1_RST"] = $n
Add-BlockedBy $n $dep["D1_DATA"]

# D2
$n = New-TaskIssue "[D2] Leakage audit (held-out combo)" (Body @"
## AGARAMUTHALVAN + Jayasuriya

- [ ] train/val have ZERO low-light+blur rows
- [ ] Sign docs/CHECKLISTS.md
"@ @($dep["D1_DATA"])) @($G, $Y) @("timeline", "day-2", "gate")
$dep["D2_AUDIT"] = $n
Add-BlockedBy $n $dep["D1_DATA"]

$n = New-TaskIssue "[D2] GATE: Smoke test all 5 models" (Body @"
## Whole team — each **pair** with their **QA**

| Model | Pair | QA |
|-------|------|-----|
| AE | Pranesh, Jayasuriya | AGARAMUTHALVAN |
| DnCNN | Karishma, AGARAMUTHALVAN | Jayasuriya |
| U-Net | Jaswanth, Karishma | Jayasuriya |
| MPRNet | Jaswanth, Pranesh | AGARAMUTHALVAN |
| Restormer | Pranesh, Ashwini | AGARAMUTHALVAN + Jayasuriya |

Each: forward + backward + ~20 train steps → PR comment from QA
Jaswanth chairs short gate meeting.
"@ @($dep["D1_AE"], $dep["D1_DNCNN"], $dep["D1_UNET"], $dep["D1_MPR"], $dep["D1_RST"], $dep["D2_AUDIT"])) $All @("timeline", "day-2", "gate")
$dep["D2_GATE"] = $n
foreach ($b in @($dep["D1_AE"], $dep["D1_DNCNN"], $dep["D1_UNET"], $dep["D1_MPR"], $dep["D1_RST"], $dep["D2_AUDIT"])) { Add-BlockedBy $n $b }

# D3
$n = New-TaskIssue "[D3] Freeze manifest v1.0 (trio PR)" (Body @"
## Data trio — all three must approve merge

- [ ] Tag manifest-v1.0
- [ ] Rule: no silent manifest edits after today
"@ @($dep["D2_GATE"])) @($J, $A, $P) @("timeline", "day-3", "squad-data")
$dep["D3_FREEZE"] = $n
Add-BlockedBy $n $dep["D2_GATE"]

# D4-7 train (parallel after D3)
$trains = @(
  @{ T = "[D4-7] Train Autoencoder"; B = "Pair train on v1.0 only"; As = @($P,$Y); K = "TR_AE" },
  @{ T = "[D4-7] Train DnCNN"; B = "Pair train + QA loop"; As = @($K,$G); K = "TR_DN" },
  @{ T = "[D4-7] Train U-Net"; B = "Pair train; Jayasuriya QA ongoing"; As = @($J,$K); K = "TR_UN" },
  @{ T = "[D4-7] Train MPRNet-lite"; B = "Watch GPU OOM; shrink if needed"; As = @($J,$P); K = "TR_MPR" },
  @{ T = "[D4-7] Train Restormer-lite"; B = "Pair train"; As = @($P,$A); K = "TR_RST" }
)
foreach ($t in $trains) {
  $num = New-TaskIssue $t.T (Body $t.B @($dep["D3_FREEZE"])) $t.As @("timeline", "squad-model")
  $dep[$t.K] = $num
  Add-BlockedBy $num $dep["D3_FREEZE"]
}

$n = New-TaskIssue "[D5-8] Metrics pipeline + frozen test list" (Body @"
## AGARAMUTHALVAN + Jayasuriya

- [ ] PSNR, SSIM, params, timing
- [ ] Same test manifest for all 5 models
"@ @($dep["D3_FREEZE"])) @($G, $Y) @("timeline", "squad-eval")
$dep["METRICS"] = $n
Add-BlockedBy $n $dep["D3_FREEZE"]

# D7 gate
$n = New-TaskIssue "[D7] GATE: Freeze training (all squads)" (Body @"
## Each pair picks best **validation** checkpoint — stop new runs

Jaswanth confirms in standup all 5 done.
"@ @($dep["TR_AE"], $dep["TR_DN"], $dep["TR_UN"], $dep["TR_MPR"], $dep["TR_RST"])) $All @("timeline", "day-7", "gate")
$dep["D7_GATE"] = $n
foreach ($b in @($dep["TR_AE"], $dep["TR_DN"], $dep["TR_UN"], $dep["TR_MPR"], $dep["TR_RST"])) { Add-BlockedBy $n $b }

# D8
$n = New-TaskIssue "[D8] One coursework notebook" (Body @"
## Everyone adds cells; Jaswanth merges

- [ ] Same frozen test in every eval cell
- [ ] Comparison table in CHECKLISTS
"@ @($dep["D7_GATE"], $dep["METRICS"])) $All @("timeline", "day-8")
$dep["D8_NB"] = $n
Add-BlockedBy $n $dep["D7_GATE"]
Add-BlockedBy $n $dep["METRICS"]

# D9
$n = New-TaskIssue "[D9] Report assembly (student-written)" (Body @"
| Part | Lead |
|------|------|
| Intro/abstract | Jaswanth |
| Related work + dataset | Ashwini |
| Implementation | Pranesh |
| Methodology | Karishma |
| Results tables QA | AGARAMUTHALVAN |
| Comparison | Jayasuriya |

- [ ] Cover sheet 100% with evidence
"@ @($dep["D8_NB"])) $All @("timeline", "day-9")
$dep["D9_REP"] = $n
Add-BlockedBy $n $dep["D8_NB"]

# D10
$n = New-TaskIssue "[D10] QA sign-off + Myplace submit" (Body @"
- [ ] Notebook full rerun (AGARAMUTHALVAN + Jayasuriya)
- [ ] CHECKLISTS signed
- [ ] Jaswanth uploads; all six confirm Week 11 date
"@ @($dep["D9_REP"])) @($G, $Y, $J) @("timeline", "day-10", "gate")
$dep["D10_SUB"] = $n
Add-BlockedBy $n $dep["D9_REP"]

Write-Host "Created timeline through #$n"
Write-Host "View: https://github.com/$Repo/issues"