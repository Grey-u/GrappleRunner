@echo off
rem ===========================================================================
rem  Night_Run.bat - one double-click, then leave the PC alone (1 Jan 2027).
rem  Close Unreal first. It writes what it is doing to Saved\Tests\night.log.
rem   1. builds the game
rem   2. plays every line of Scripts\night_tests.txt by itself:  level, then what to do
rem   3. lists everything the game loads by name
rem   4. makes the standalone game in Saved\StagedBuilds\Windows - 30 to 90 minutes
rem   5. runs that game: a short test of each level, then 5 minutes without stopping (longer: Tools\0d_Long_Run_Test.bat)
rem ===========================================================================
setlocal enabledelayedexpansion
cd /d "%~dp0.."
set LOG=Saved\Tests\night.log
set ENGINE=C:\Program Files\Epic Games\UE_5.8\Engine
set UE="%ENGINE%\Binaries\Win64\UnrealEditor.exe"
set PROJ="%CD%\GrappleRunner.uproject"
echo !TIME! START> %LOG%
rem Ask Unreal to close, give it a minute, then close it for certain. Only run this when PC_TURNS.md says it's your turn.
taskkill /IM UnrealEditor.exe > nul 2>&1
ping -n 60 127.0.0.1 > nul
taskkill /F /IM UnrealEditor.exe > nul 2>&1
ping -n 8 127.0.0.1 > nul
if "%1"=="package" goto package
if "%1"=="run" goto run

echo !TIME! BUILD>> %LOG%
call "%ENGINE%\Build\BatchFiles\Build.bat" GrappleRunnerEditor Win64 Development -Project=%PROJ% -WaitMutex > Saved\rebuild_log.txt 2>&1
if errorlevel 1 (
  echo !TIME! BUILD FAILED>> %LOG%
  exit /b 1
)
echo !TIME! BUILD OK>> %LOG%
echo STARTED !TIME!> Saved\Tests\vr_tests.log
set N=0
for /f "usebackq tokens=1* delims=|" %%M in ("Scripts\night_tests.txt") do (
  set /a N+=1
  echo !TIME! TEST !N! %%M %%N>> %LOG%
  echo TEST !TIME! %%M %%N>> Saved\Tests\vr_tests.log
  start /wait "" %UE% %PROJ% %%M -game -emulatestereo -windowed -resx=4128 -resy=2208 -ForceRes -novsync -nosplash -unattended -log=Night!N!.log -ExecCmds="%%N"
)
echo ALL DONE !TIME!>> Saved\Tests\vr_tests.log

:package
echo !TIME! EDITOR BUILD>> %LOG%
call "%ENGINE%\Build\BatchFiles\Build.bat" GrappleRunnerEditor Win64 Development -Project=%PROJ% -WaitMutex > Saved\rebuild_log.txt 2>&1
echo !TIME! LIST>> %LOG%
"%ENGINE%\Binaries\Win64\UnrealEditor-Cmd.exe" %PROJ% -run=pythonscript -script="%CD%\Scripts\make_cook_list.py" -unattended -nosplash -log=NightList.log > nul 2>&1
rem Big textures can use up the memory. Finished ones are remembered, so if it stops we simply start again, up to 6 times.
rem corelimit: how many jobs at once. Fewer = slower, but needs less memory.
set TRY=0
:again
set /a TRY+=1
echo !TIME! PACKAGE try !TRY!>> %LOG%
call "%ENGINE%\Build\BatchFiles\RunUAT.bat" BuildCookRun -project=%PROJ% -noP4 -platform=Win64 -clientconfig=Development -build -cook -iterate -stage -pak -iostore -compressed -prereqs -nodebuginfo -unattended -utf8output -AdditionalCookerOptions="-corelimit=4" > Saved\Tests\package_log.txt 2>&1
if not errorlevel 1 goto packed
copy /y Saved\Tests\package_log.txt Saved\Tests\package_log_try!TRY!.txt > nul
if !TRY! LSS 6 goto again
echo !TIME! PACKAGE FAILED>> %LOG%
exit /b 1
:packed
echo !TIME! PACKAGE OK>> %LOG%

:run
set GAME="%CD%\Saved\StagedBuilds\Windows\GrappleRunner.exe"
echo !TIME! GAME endless>> %LOG%
start /wait "" %GAME% L_EndlessRun -nohmd -windowed -resx=1920 -resy=1080 -novsync -unattended -log=GameEndless.log -ExecCmds="gr.VrTest 0"
echo !TIME! GAME portal>> %LOG%
start /wait "" %GAME% L_Hub -nohmd -windowed -resx=1920 -resy=1080 -novsync -unattended -log=GamePortal.log -ExecCmds="gr.PortalTest"
echo !TIME! GAME body>> %LOG%
start /wait "" %GAME% L_EndlessRun -nohmd -windowed -resx=1600 -resy=900 -unattended -log=Body.log -ExecCmds="gr.BodyShots"
echo !TIME! GAME birds>> %LOG%
start /wait "" %GAME% L_EndlessRun -nohmd -windowed -resx=1600 -resy=900 -unattended -log=Birds.log -ExecCmds="gr.BirdTest 1"
echo !TIME! GAME dragon>> %LOG%
start /wait "" %GAME% L_EndlessRun -nohmd -windowed -resx=1600 -resy=900 -unattended -log=Chase.log -ExecCmds="gr.ChaseTest"
echo !TIME! GAME soak>> %LOG%
start /wait "" %GAME% L_EndlessRun -nohmd -windowed -resx=1920 -resy=1080 -novsync -unattended -log=GameSoak.log -ExecCmds="gr.VrLook 1, gr.Soak 5"
echo !TIME! ALL DONE>> %LOG%
exit /b 0
