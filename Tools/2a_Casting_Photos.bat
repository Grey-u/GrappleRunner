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
set "LOG=%~dp0..\Saved\avatar\casting\log.txt"
set "LIST=%~dp0..\Saved\Autosaves\PackageRestoreData.json"
echo It is finished when this window says ALL DONE. Unreal opens and closes about 8 times.
rem Each round photographs a few people, then Unreal closes to empty the memory. 14 rounds at most, in case one crashes.
for /L %%I in (1,1,14) do (
  if exist "%LIST%" move /Y "%LIST%" "%LIST%.old" >nul
  start "" /wait "%ENGINE%\Binaries\Win64\UnrealEditor.exe" "%PROJ%" -unattended -nosplash -ExecCmds="py %PUBLIC:\=/%/gr_casting.py"
  findstr /C:"ALL DONE" "%LOG%" >nul && goto finished
)
:finished
echo ALL DONE
