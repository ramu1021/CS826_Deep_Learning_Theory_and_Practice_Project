# Push detailed bodies from .github/ISSUES/bodies/ to live GitHub issues #8-27
$root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$repo = "ramu1021/CS826_Deep_Learning_Theory_and_Practice_Project"
8..27 | ForEach-Object {
  $name = "issue-{0:D2}.md" -f $_
  $f = Join-Path $root ".github\ISSUES\bodies\$name"
  if (Test-Path $f) {
    gh issue edit $_ --repo $repo --body-file $f
    Write-Host "Updated #$_"
    Start-Sleep -Milliseconds 800
  }
}