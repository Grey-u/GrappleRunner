@echo off
rem ===========================================================================
rem  VR_Speed_Test.bat - measures the game drawn for TWO EYES, without a headset.
rem  Close Unreal first, then double-click. It plays the endless run by itself, once
rem  for every line in Scripts\vr_tests.txt, about 2 minutes each. Windows close themselves.
rem  Each line is a list of settings to try, with a comma between them.
rem  Read the results with:  python Scripts\read_vr.py
rem ===========================================================================
setlocal enabledelayedexpansion
cd /d "%~dp0.."
set UE="C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe"
echo STARTED !TIME!> Saved\Tests\vr_tests.log
for /f "usebackq delims=" %%L in ("Scripts\vr_tests.txt") do (
  echo Testing: %%L
  echo TEST !TIME! %%L>> Saved\Tests\vr_tests.log
  start /wait "" %UE% "%CD%\GrappleRunner.uproject" L_EndlessRun -game -emulatestereo -windowed -resx=4128 -resy=2208 -ForceRes -novsync -nosplash -log=VrTest.log -ExecCmds="%%L"
)
echo ALL DONE !TIME!>> Saved\Tests\vr_tests.log
exit /b 0
