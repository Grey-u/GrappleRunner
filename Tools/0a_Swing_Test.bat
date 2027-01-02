@echo off
rem 0a_Swing_Test.bat - packages the standalone game, then plays the old swing and the new one by itself, without drawing
rem anything, to compare them. "1" is the autopilot, "2" the clumsy pretend player. Close Unreal first.
rem Results: Saved\Tests\swing.log and the recordings in Saved\StagedBuilds\Windows\GrappleRunner\Saved\Tests
setlocal enabledelayedexpansion
cd /d "%~dp0.."
set LOG=Saved\Tests\swing.log
set ENGINE=C:\Program Files\Epic Games\UE_5.8\Engine
set PROJ="%CD%\GrappleRunner.uproject"
echo !TIME! BUILD> %LOG%
rem New settings change how the game's files are stored, so the whole game is packaged again. If Unreal is open the first build
rem fails and we stop there: this file never closes Unreal by itself.
call "%ENGINE%\Build\BatchFiles\Build.bat" GrappleRunnerEditor Win64 Development -Project=%PROJ% -WaitMutex > Saved\rebuild_log.txt 2>&1
if errorlevel 1 (
  echo !TIME! BUILD FAILED>> %LOG%
  exit /b 1
)
if not exist Saved\Tests\swing_package.txt goto quick
echo !TIME! PACKAGE>> %LOG%
call "%ENGINE%\Build\BatchFiles\RunUAT.bat" BuildCookRun -project=%PROJ% -noP4 -platform=Win64 -clientconfig=Development -build -cook -iterate -stage -pak -iostore -compressed -prereqs -nodebuginfo -unattended -utf8output -AdditionalCookerOptions="-corelimit=4" > Saved\Tests\package_log.txt 2>&1
if errorlevel 1 (
  echo !TIME! PACKAGE FAILED>> %LOG%
  exit /b 1
)
goto play
:quick
rem Only the code changed, no new settings: building the program is enough. (Make a file Saved\Tests\swing_package.txt to package everything.)
call "%ENGINE%\Build\BatchFiles\Build.bat" GrappleRunner Win64 Development -Project=%PROJ% -WaitMutex > Saved\rebuild_game_log.txt 2>&1
if errorlevel 1 (
  echo !TIME! GAME BUILD FAILED>> %LOG%
  exit /b 1
)
copy /y Binaries\Win64\GrappleRunner.exe Saved\StagedBuilds\Windows\GrappleRunner\Binaries\Win64\ > nul
:play
rem What to play: each line of Scripts\swing_runs.txt is "weight player", like "1 2".
for /f "tokens=1,2" %%W in (Scripts\swing_runs.txt) do (
  echo !TIME! RUN weight %%W player %%X>> %LOG%
  start /wait "" "%CD%\Saved\StagedBuilds\Windows\GrappleRunner.exe" L_EndlessRun -nohmd -nullrhi -nosound -benchmark -fps=90 -unattended -log=Swing%%W%%X.log -ExecCmds="gr.Weight %%W, gr.Soak 3 %%X"
  findstr /c:"SOAK" /c:"RESCUE" /c:"Fatal" /c:"Recording saved" Saved\StagedBuilds\Windows\GrappleRunner\Saved\Logs\Swing%%W%%X.log >> %LOG%
)
echo !TIME! ALL DONE>> %LOG%
