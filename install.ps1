$ErrorActionPreference='Stop'; $ProgressPreference='SilentlyContinue'
$r=Invoke-RestMethod 'https://services.api.unity.com/unity/editor/release/v1/releases?version=6000.6.4f1&platform=WINDOWS&architecture=X86_64'
$d=$r.results[0].downloads | Where-Object { $_.platform -eq 'WINDOWS' -and $_.architecture -eq 'X86_64' } | Select-Object -First 1
$d.url
curl.exe -sSL -o "$env:RUNNER_TEMP\unity.exe" $d.url
Start-Process "$env:RUNNER_TEMP\unity.exe" -ArgumentList '/S','/D=C:\Unity' -Wait
Remove-Item "$env:RUNNER_TEMP\unity.exe"
Get-Item C:\Unity\Editor\Unity.exe | Select-Object FullName,@{n='v';e={$_.VersionInfo.ProductVersion}}
