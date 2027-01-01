@echo off
rem 0l_Chase.bat - builds the editor version, brings in Halfsong's attacks (only if they are not in yet) and tests the chase. Close Unreal first.
setlocal enabledelayedexpansion
cd /d "%~dp0.."
set ENGINE=C:\Program Files\Epic Games\UE_5.8\Engine
echo !TIME! BUILD> Saved\Tests\chase.log
call "%ENGINE%\Build\BatchFiles\Build.bat" GrappleRunnerEditor Win64 Development -Project="%CD%\GrappleRunner.uproject" -WaitMutex > Saved\rebuild_log.txt 2>&1
if errorlevel 1 (
  echo !TIME! BUILD FAILED>> Saved\Tests\chase.log
  exit /b 1
)
if exist Content\GrappleRunner\Halfsong\Animations\A_Halfsong_CorkDrill.uasset goto play
echo !TIME! IMPORT>> Saved\Tests\chase.log
"%ENGINE%\Binaries\Win64\UnrealEditor-Cmd.exe" "%CD%\GrappleRunner.uproject" -run=pythonscript -script="%CD%\Scripts\import_attacks.py" -unattended -nosplash -log=Attacks.log -AllowCommandletRendering
:play
echo !TIME! PLAY>> Saved\Tests\chase.log
start /wait "" "%ENGINE%\Binaries\Win64\UnrealEditor.exe" "%CD%\GrappleRunner.uproject" L_EndlessRun -game -nohmd -windowed -resx=1600 -resy=900 -nosplash -unattended -log=Chase.log -ExecCmds="gr.ChaseTest"
echo !TIME! DONE>> Saved\Tests\chase.log
