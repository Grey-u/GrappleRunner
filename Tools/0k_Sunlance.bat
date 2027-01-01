@echo off
rem 0k_Sunlance.bat - builds the editor version, brings in the Sunlance and photographs it in the game. Close Unreal first.
setlocal enabledelayedexpansion
cd /d "%~dp0.."
set ENGINE=C:\Program Files\Epic Games\UE_5.8\Engine
echo !TIME! BUILD> Saved\Tests\sunlance.log
call "%ENGINE%\Build\BatchFiles\Build.bat" GrappleRunnerEditor Win64 Development -Project="%CD%\GrappleRunner.uproject" -WaitMutex > Saved\rebuild_log.txt 2>&1
if errorlevel 1 (
  echo !TIME! BUILD FAILED>> Saved\Tests\sunlance.log
  exit /b 1
)
echo !TIME! SCRIPT>> Saved\Tests\sunlance.log
"%ENGINE%\Binaries\Win64\UnrealEditor-Cmd.exe" "%CD%\GrappleRunner.uproject" -run=pythonscript -script="%CD%\Scripts\import_sunlance.py" -unattended -nosplash -log=Sunlance.log -AllowCommandletRendering
echo !TIME! PHOTOS>> Saved\Tests\sunlance.log
start /wait "" "%ENGINE%\Binaries\Win64\UnrealEditor.exe" "%CD%\GrappleRunner.uproject" L_EndlessRun -game -nohmd -windowed -resx=1600 -resy=900 -nosplash -unattended -log=SunPhotos.log -ExecCmds="gr.BodyShots"
echo !TIME! DONE>> Saved\Tests\sunlance.log
