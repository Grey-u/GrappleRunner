@echo off
rem =====================================================================================
rem  Opens Unreal with Claude's helper, which runs jobs from Saved\claude\do.txt.
rem  It closes by itself after 60 minutes without work. Close Unreal first.
rem =====================================================================================
set "ENGINE=C:\Program Files\Epic Games\UE_5.8\Engine"
set "PROJ=%~dp0..\GrappleRunner.uproject"
set "LIST=%~dp0..\Saved\Autosaves\PackageRestoreData.json"
tasklist /FI "IMAGENAME eq UnrealEditor.exe" | find /I "UnrealEditor.exe" >nul && (echo Unreal is already open. Check PC_TURNS.md, close Unreal, then run me again. & pause & exit /b 1)
if exist "%LIST%" move /Y "%LIST%" "%LIST%.old" >nul
copy /Y "%~dp0..\Scripts\unreal_helper.py" "%PUBLIC%\gr_helper.py" >nul
start "" "%ENGINE%\Binaries\Win64\UnrealEditor.exe" "%PROJ%" -unattended -nosplash -ExecCmds="py %PUBLIC:\=/%/gr_helper.py"
