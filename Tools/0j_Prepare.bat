@echo off
rem 0j_Prepare.bat - builds the editor version, brings in the Shard and checks which packs nothing uses. Close Unreal first. Moves nothing.
setlocal enabledelayedexpansion
cd /d "%~dp0.."
set ENGINE=C:\Program Files\Epic Games\UE_5.8\Engine
echo !TIME! BUILD> Saved\Tests\prepare.log
call "%ENGINE%\Build\BatchFiles\Build.bat" GrappleRunnerEditor Win64 Development -Project="%CD%\GrappleRunner.uproject" -WaitMutex > Saved\rebuild_log.txt 2>&1
if errorlevel 1 (
  echo !TIME! BUILD FAILED>> Saved\Tests\prepare.log
  exit /b 1
)
echo !TIME! SCRIPT>> Saved\Tests\prepare.log
"%ENGINE%\Binaries\Win64\UnrealEditor-Cmd.exe" "%CD%\GrappleRunner.uproject" -run=pythonscript -script="%CD%\Scripts\prepare_jan1.py" -unattended -nosplash -log=Prepare.log -AllowCommandletRendering
echo !TIME! DONE>> Saved\Tests\prepare.log
