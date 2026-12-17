# Registers the Windows scheduled tasks that replace the GitHub Actions jobs (the trader's call, 17 Dec 2026).
# Run once from the repo root:  powershell -ExecutionPolicy Bypass -File tools\local_jobs_setup.ps1
# Remove them:                   Get-ScheduledTask -TaskName 'SignalResearch*' | Unregister-ScheduledTask -Confirm:$false
# The tasks run only while this user is logged on; a run missed while the PC was off starts when it is next on.
$repo = Split-Path $PSScriptRoot -Parent
$py = (Get-Command python).Source
$pyw = Join-Path (Split-Path $py) 'pythonw.exe'
if (Test-Path $pyw) { $py = $pyw }
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 45) -MultipleInstances IgnoreNew
$days = 'Monday','Tuesday','Wednesday','Thursday','Friday'
$jobs = @(
    @{ Name = 'SignalResearch press wires'; Arg = 'press';
       Trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).Date -RepetitionInterval (New-TimeSpan -Hours 1) },
    @{ Name = 'SignalResearch FP2 fill';    Arg = 'fp2-fill';
       Trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek $days -At '14:45'; Utc = '14:45' },
    @{ Name = 'SignalResearch FP2 signal';  Arg = 'fp2-signal';
       Trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek $days -At '19:40'; Utc = '19:40' },
    @{ Name = 'SignalResearch daily data';  Arg = 'daily';
       Trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek $days -At '07:15' }
)
foreach ($j in $jobs) {
    # FP2's times are fixed in UTC (its frozen rules say 19:40 UTC), so they do not move when UK clocks change.
    if ($j.Utc) { $j.Trigger.StartBoundary = (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd') + "T$($j.Utc):00Z" }
    $action = New-ScheduledTaskAction -Execute $py -Argument "tools\local_job.py $($j.Arg)" -WorkingDirectory $repo
    Register-ScheduledTask -TaskName $j.Name -Action $action -Trigger $j.Trigger -Settings $settings `
        -Description 'Replaces a GitHub Actions job (17 Dec 2026). See tools/local_job.py.' -Force | Out-Null
    Write-Output "registered: $($j.Name)"
}
