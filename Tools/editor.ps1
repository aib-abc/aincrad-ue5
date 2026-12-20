param([string]$task="probe",[string]$level="all",[string]$mode="cmd",[string]$size="1920",[string]$cams="01")
$ErrorActionPreference="Stop"
$root=(Get-Item -LiteralPath (Join-Path $PSScriptRoot '..')).FullName
$proj=Join-Path $root 'UE5\Aincrad.uproject'
$bin='D:\Epic Games\UE_5.6\Engine\Binaries\Win64\UnrealEditor-Cmd.exe'
if($env:AINCRAD_EDITOR){$bin=$env:AINCRAD_EDITOR}
if(!(Test-Path -LiteralPath $bin)){throw "UnrealEditor-Cmd.exe missing"}
$script=Join-Path $root ('UE5\Content\Python\'+$task+'.py')
$log=Join-Path $root ('work\'+$task+'_'+$level+'.log')
New-Item -ItemType Directory -Path (Join-Path $root 'work') -Force | Out-Null
$env:AINCRAD_LEVEL=$level
$env:AINCRAD_SIZE=$size
$env:AINCRAD_SHOTS=$cams
$env:UE_LOCAL_CACHE=Join-Path $root 'work\DerivedDataCache'
[Environment]::SetEnvironmentVariable('UE-LocalDataCachePath',$env:UE_LOCAL_CACHE,'Process')
$params=@(('"'+$proj+'"'),'-unattended','-NoSplash','-NoSound','-NoLoadingScreen','-NoSourceControl','-nop4','-NoLiveCoding','-NoAutoSave','-dx12','-RenderOffscreen','-NoLogTimes','-NoCrashDialog','-NoPause','-NoXGE','-NoRHIThread','-NoHotReloadFromIDE','-NoAssetRegistryCacheRead','-NoShaderWorkerDebugInfo',('-abslog="'+$log+'"'))
if($mode -eq 'assets'){
    $params=@($params | Where-Object { $_ -notin @('-dx12','-RenderOffscreen') })
    $params+=@('-nullrhi','-run=pythonscript',('-script="'+$script+'"'))
}
elseif($mode -eq 'cmd'){$params+=@('-run=pythonscript','-AllowCommandletRendering',('-script="'+$script+'"'))}
else{$params+=@('-windowed','-ResX=1280','-ResY=720',('-ExecutePythonScript="'+$script+'"'))}
$editorProcess=Start-Process -FilePath $bin -ArgumentList $params -WindowStyle Hidden -WorkingDirectory (Split-Path $proj) -PassThru
Write-Output "PID $($editorProcess.Id)  $log"
$editorProcess.WaitForExit()
Write-Output "exit $($editorProcess.ExitCode)"
Get-Content -LiteralPath $log -Tail 10
if ($editorProcess.ExitCode -eq 0 -and $task -eq 'publish' -and !(Select-String -LiteralPath $log -Pattern 'AINCRAD CAPTURE COMPLETE' -Quiet)) {
    Select-String -LiteralPath $log -Pattern 'LogPython: Error:' -Context 0,20
    throw 'UE exited without completing the capture batch.'
}
exit $editorProcess.ExitCode


