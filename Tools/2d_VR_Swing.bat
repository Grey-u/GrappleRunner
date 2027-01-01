@echo off
rem =====================================================================================
rem  Double-click me to make the 360 VR video of the swinging. Close Unreal first.
rem  Saved\vr\swing_mode.txt says "test" (still pictures) or "film" (the whole video).
rem =====================================================================================
set "ENGINE=C:\Program Files\Epic Games\UE_5.8\Engine"
set "PROJ=%~dp0..\GrappleRunner.uproject"
tasklist /FI "IMAGENAME eq UnrealEditor.exe" | find /I "UnrealEditor.exe" >nul && (echo Unreal is already open. Check PC_TURNS.md, close Unreal, then run me again. & pause & exit /b 1)
echo This window makes the swinging video. It runs a test, waits while Claude checks the pictures, then films. 6 rounds at most.
for /L %%I in (1,1,6) do call :round
echo ALL DONE
exit /b 0

:round
rem wait until swing_mode.txt says test or film (Claude writes it). "stop" ends it. Gives up after 30 minutes
set TRIES=0
:waiting
findstr /B /C:"stop" "%~dp0..\Saved\vr\swing_mode.txt" >nul && exit /b 0
findstr /B /C:"test" /C:"film" "%~dp0..\Saved\vr\swing_mode.txt" >nul && goto run
set /a TRIES+=1
if %TRIES% GTR 180 (echo stop> "%~dp0..\Saved\vr\swing_mode.txt" & exit /b 0)
ping -n 11 127.0.0.1 >nul
goto waiting
:run
copy /Y "%~dp0..\Scripts\vr_swing.py" "%PUBLIC%\gr_vr_swing.py" >nul
start "" /wait "%ENGINE%\Binaries\Win64\UnrealEditor.exe" "%PROJ%" -unattended -nosplash -usefixedtimestep -fps=60 -ExecCmds="py %PUBLIC:\=/%/gr_vr_swing.py"
echo wait> "%~dp0..\Saved\vr\swing_mode.txt"
exit /b 0
