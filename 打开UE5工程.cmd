@echo off
setlocal
cd /d "%~dp0"
set "UE-LocalDataCachePath=%~dp0work\DerivedDataCache"
set "EDITOR=D:\Epic Games\UE_5.6\Engine\Binaries\Win64\UnrealEditor.exe"
if defined AINCRAD_EDITOR set "EDITOR=%AINCRAD_EDITOR%"
if not exist "%EDITOR%" (
    echo Please choose UE 5.6 to open the project.
    start "" "%~dp0UE5\Aincrad.uproject"
    exit /b
)
start "" "%EDITOR%" "%~dp0UE5\Aincrad.uproject" /Game/Aincrad/Maps/L_01_Castle -dx12 -sm6
endlocal
