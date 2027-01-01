@echo off
rem =====================================================================================
rem  Double-click me to make the 3D VR video of the load-in area. Close Unreal first.
rem  Saved\vr\mode.txt says "test" (three still pictures) or "film" (the whole video).
rem =====================================================================================
set "ENGINE=C:\Program Files\Epic Games\UE_5.8\Engine"
set "PROJ=%~dp0..\GrappleRunner.uproject"
tasklist /FI "IMAGENAME eq UnrealEditor.exe" | find /I "UnrealEditor.exe" >nul && (echo Unreal is already open. Check PC_TURNS.md, close Unreal, then run me again. & pause & exit /b 1)
copy /Y "%~dp0..\Scripts\vr_film.py" "%PUBLIC%\gr_vr_film.py" >nul
start "" /wait "%ENGINE%\Binaries\Win64\UnrealEditor.exe" "%PROJ%" -unattended -nosplash -usefixedtimestep -fps=30 -ExecCmds="py %PUBLIC:\=/%/gr_vr_film.py"
