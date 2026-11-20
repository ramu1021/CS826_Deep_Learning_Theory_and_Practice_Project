# Links GitHub "blocked by" for issues #8-#27
$ErrorActionPreference = "Stop"
$Repo = "ramu1021/CS826_Deep_Learning_Theory_and_Practice_Project"

$edges = @(
  @{ blocked = 10; blocking = 8 }, @{ blocked = 11; blocking = 8 }, @{ blocked = 12; blocking = 8 },
  @{ blocked = 13; blocking = 8 }, @{ blocked = 14; blocking = 8 }, @{ blocked = 15; blocking = 8 },
  @{ blocked = 16; blocking = 10 }, @{ blocked = 16; blocking = 11 }, @{ blocked = 16; blocking = 12 },
  @{ blocked = 16; blocking = 13 }, @{ blocked = 16; blocking = 14 }, @{ blocked = 16; blocking = 15 },
  @{ blocked = 17; blocking = 16 },
  @{ blocked = 18; blocking = 17 }, @{ blocked = 19; blocking = 17 }, @{ blocked = 20; blocking = 17 },
  @{ blocked = 21; blocking = 17 }, @{ blocked = 22; blocking = 17 }, @{ blocked = 23; blocking = 17 },
  @{ blocked = 24; blocking = 18 }, @{ blocked = 24; blocking = 19 }, @{ blocked = 24; blocking = 20 },
  @{ blocked = 24; blocking = 21 }, @{ blocked = 24; blocking = 22 },
  @{ blocked = 25; blocking = 24 }, @{ blocked = 25; blocking = 23 },
  @{ blocked = 26; blocking = 25 },
  @{ blocked = 27; blocking = 26 }
)

function Get-NodeId($num) {
  gh api "repos/$Repo/issues/$num" --jq .node_id
}

foreach ($e in $edges) {
  $bid = Get-NodeId $e.blocked
  $kid = Get-NodeId $e.blocking
  $json = "{`"query`":`"mutation { addBlockedBy(input: { issueId: \`"$bid\`", blockingIssueId: \`"$kid\`" }) { clientMutationId } }`"}"
  $tmp = New-TemporaryFile
  [IO.File]::WriteAllText($tmp.FullName, $json)
  $result = gh api graphql --input $tmp 2>&1
  Remove-Item $tmp
  if ($LASTEXITCODE -ne 0) { Write-Warning "#$($e.blocked) <- #$($e.blocking): $result" }
  else { Write-Host "OK #$($e.blocked) blocked by #$($e.blocking)" }
}