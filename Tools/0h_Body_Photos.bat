@echo off
rem 0h_Body_Photos.bat - builds the game and photographs the player's body (about 2 minutes). Close Unreal first.
setlocal enabledelayedexpansion
cd /d "%~dp0.."
set ENGINE=C:\Program Files\Epic Games\UE_5.8\Engine
set PROJ="%CD%\GrappleRunner.uproject"
rem Ask Unreal to close, wait, then close it for certain.
tasklist | find /i "UnrealEditor.exe" > nul && (
  taskkill /IM UnrealEditor.exe > nul 2>&1
  ping -n 30 127.0.0.1 > nul
  taskkill /F /IM UnrealEditor.exe > nul 2>&1
  ping -n 6 127.0.0.1 > nul
)
echo !TIME! BUILD> Saved\Tests\body.log
call "%ENGINE%\Build\BatchFiles\Build.bat" GrappleRunnerEditor Win64 Development -Project=%PROJ% -WaitMutex > Saved\rebuild_log.txt 2>&1
if errorlevel 1 (
  echo !TIME! BUILD FAILED>> Saved\Tests\body.log
  exit /b 1
)
echo !TIME! PHOTOS>> Saved\Tests\body.log
start /wait "" "%ENGINE%\Binaries\Win64\UnrealEditor.exe" %PROJ% L_EndlessRun -game -nohmd -windowed -resx=1600 -resy=900 -nosplash -unattended -log=Body.log -ExecCmds="gr.BodyShots"
echo !TIME! DONE>> Saved\Tests\body.log
