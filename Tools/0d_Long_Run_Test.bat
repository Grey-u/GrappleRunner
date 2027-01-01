@echo off
rem ===========================================================================
rem  0d_Long_Run_Test.bat - plays the endless run many times faster than real
rem  life, without drawing it, to find places where you get stuck or fall.
rem  Close Unreal first. Results: Saved\Tests\longrun.log
rem ===========================================================================
setlocal enabledelayedexpansion
cd /d "%~dp0.."
set LOG=Saved\Tests\longrun.log
set ENGINE=C:\Program Files\Epic Games\UE_5.8\Engine
set PROJ="%CD%\GrappleRunner.uproject"
echo !TIME! BUILD> %LOG%
call "%ENGINE%\Build\BatchFiles\Build.bat" GrappleRunnerEditor Win64 Development -Project=%PROJ% -WaitMutex > Saved\rebuild_log.txt 2>&1
if errorlevel 1 (
  echo !TIME! BUILD FAILED>> %LOG%
  exit /b 1
)
rem Each run gets a different random route. The numbers are frames a second: the swing has to feel the same at all of them.
set N=0
for %%W in (200 72 200 72) do (
  set /a N+=1
  echo !TIME! RUN !N! fps %%W>> %LOG%
  start /wait "" "%ENGINE%\Binaries\Win64\UnrealEditor.exe" %PROJ% L_EndlessRun -game -nullrhi -nosound -benchmark -fps=%%W -nosplash -unattended -log=Long!N!.log -ExecCmds="gr.Soak 4 1"
  findstr /c:"SOAK" /c:"RESCUE" /c:"CAVE " /c:"Fatal" Saved\Logs\Long!N!.log >> %LOG%
)
echo !TIME! ALL DONE>> %LOG%
