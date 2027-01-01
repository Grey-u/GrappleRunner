@echo off
rem =====================================================================================
rem  Double-click me to photograph Epic's 29 ready-made people, so you can pick the base avatar.
rem  No sign-in needed. I open Unreal and take about 30 minutes. Leave Unreal alone while it works.
rem  The photos go to Saved\avatar\casting. Nothing in the game is changed.
rem =====================================================================================
set "ENGINE=C:\Program Files\Epic Games\UE_5.8\Engine"
set "PROJ=%~dp0..\GrappleRunner.uproject"
tasklist /FI "IMAGENAME eq UnrealEditor.exe" | find /I "UnrealEditor.exe" >nul && (echo Unreal is already open. Check PC_TURNS.md, close Unreal, then run me again. & pause & exit /b 1)
copy /Y "%~dp0..\Scripts\casting_photos.py" "%PUBLIC%\gr_casting.py" >nul
start "" "%ENGINE%\Binaries\Win64\UnrealEditor.exe" "%PROJ%" -ExecCmds="py %PUBLIC:\=/%/gr_casting.py"
echo Unreal is starting. It is finished when Saved\avatar\casting\log.txt says ALL DONE.
pause
