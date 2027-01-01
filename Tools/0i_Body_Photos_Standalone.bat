@echo off
rem 0i_Body_Photos_Standalone.bat - builds only the standalone game's program, puts it in the packaged game and photographs the
rem player's body. Works while Unreal is open, because it doesn't touch Unreal. Only for code changes: new models need a full package.
setlocal enabledelayedexpansion
cd /d "%~dp0.."
set ENGINE=C:\Program Files\Epic Games\UE_5.8\Engine
set PROJ="%CD%\GrappleRunner.uproject"
echo !TIME! BUILD> Saved\Tests\body.log
call "%ENGINE%\Build\BatchFiles\Build.bat" GrappleRunner Win64 Development -Project=%PROJ% -WaitMutex > Saved\rebuild_game_log.txt 2>&1
if errorlevel 1 (
  echo !TIME! BUILD FAILED>> Saved\Tests\body.log
  exit /b 1
)
copy /y Binaries\Win64\GrappleRunner.exe Saved\StagedBuilds\Windows\GrappleRunner\Binaries\Win64\ > nul
echo !TIME! PHOTOS>> Saved\Tests\body.log
start /wait "" "%CD%\Saved\StagedBuilds\Windows\GrappleRunner.exe" L_EndlessRun -nohmd -windowed -resx=1600 -resy=900 -unattended -log=Body.log -ExecCmds="gr.BodyShots"
echo !TIME! BIRDS>> Saved\Tests\body.log
start /wait "" "%CD%\Saved\StagedBuilds\Windows\GrappleRunner.exe" L_EndlessRun -nohmd -windowed -resx=1600 -resy=900 -unattended -log=Birds.log -ExecCmds="gr.BirdTest"
echo !TIME! DONE>> Saved\Tests\body.log
