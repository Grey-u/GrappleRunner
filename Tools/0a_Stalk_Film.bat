@echo off
rem 0a_Stalk_Film.bat - builds the editor version, brings in Halfsong's breath and sounds (once), then films him hunting. Close Unreal first.
setlocal enabledelayedexpansion
cd /d "%~dp0.."
set ENGINE=C:\Program Files\Epic Games\UE_5.8\Engine
echo !TIME! BUILD> Saved\Tests\stalk.log
call "%ENGINE%\Build\BatchFiles\Build.bat" GrappleRunnerEditor Win64 Development -Project="%CD%\GrappleRunner.uproject" -WaitMutex > Saved\rebuild_log.txt 2>&1
if errorlevel 1 (
  echo !TIME! BUILD FAILED>> Saved\Tests\stalk.log
  exit /b 1
)
if exist Content\GrappleRunner\Halfsong\M_Halfsong_Puff.uasset goto film
echo !TIME! IMPORT>> Saved\Tests\stalk.log
"%ENGINE%\Binaries\Win64\UnrealEditor-Cmd.exe" "%CD%\GrappleRunner.uproject" -run=pythonscript -script="%CD%\Scripts\import_chase_fx.py" -unattended -nosplash -log=ChaseFx.log -AllowCommandletRendering
:film
echo !TIME! FILM>> Saved\Tests\stalk.log
start /wait "" "%ENGINE%\Binaries\Win64\UnrealEditor.exe" "%CD%\GrappleRunner.uproject" L_EndlessRun -game -nohmd -windowed -resx=1280 -resy=720 -nosplash -unattended -benchmark -fps=30 -dumpmovie -log=Stalk.log -ExecCmds="gr.StalkTest"
echo !TIME! DONE>> Saved\Tests\stalk.log
