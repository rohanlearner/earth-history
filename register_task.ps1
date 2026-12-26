# Registers a Windows Scheduled Task that runs the pipeline once every day.
# Usage (normal PowerShell, no admin needed for a user task):
#   .\register_task.ps1                # default 09:00 daily
#   .\register_task.ps1 -Time "18:30"  # custom time
#   .\register_task.ps1 -Unregister    # remove it
param(
    [string]$Time = "09:00",
    [string]$TaskName = "EarthHistoryDailyVideo",
    [switch]$Unregister
)
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$runner = Join-Path $root "run_daily.ps1"

if ($Unregister) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false -ErrorAction SilentlyContinue
    Write-Host "Removed scheduled task '$TaskName'."
    return
}

$action = New-ScheduledTaskAction -Execute "powershell.exe" `
    -Argument "-NoProfile -ExecutionPolicy Bypass -File `"$runner`""
$trigger = New-ScheduledTaskTrigger -Daily -At $Time
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable `
    -DontStopOnIdleEnd -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive

Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger `
    -Settings $settings -Principal $principal -Force | Out-Null

Write-Host "Registered '$TaskName' to run daily at $Time."
Write-Host "Test it now with:  Start-ScheduledTask -TaskName $TaskName"
