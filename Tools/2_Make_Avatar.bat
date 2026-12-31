@echo off
rem =====================================================================================
rem  Double-click me after 1_Setup_Avatar_Tools.bat. I open Unreal and build the avatar.
rem  Leave Unreal alone while it works. If a browser opens, sign in to Epic yourself.
rem =====================================================================================
set "ENGINE=C:\Program Files\Epic Games\UE_5.8\Engine"
set "PROJ=%~dp0..\GrappleRunner.uproject"
tasklist /FI "IMAGENAME eq UnrealEditor.exe" | find /I "UnrealEditor.exe" >nul && (echo Please save your work, close Unreal, then run me again. & pause & exit /b 1)
if not exist "%ENGINE%\Plugins\MetaHuman\MetaHumanCharacter\Content\Optional\TextureSynthesis" (echo MetaHuman Creator Core Data is missing. Run 1_Setup_Avatar_Tools.bat first. & pause & exit /b 1)
findstr /C:"MetaHumanCharacter" "%PROJ%" >nul || (echo MetaHuman is not switched on yet. Run 1_Setup_Avatar_Tools.bat first. & pause & exit /b 1)
rem Unreal trips over spaces in script paths, so the script is copied somewhere without any.
copy /Y "%~dp0..\Scripts\make_avatar_metahuman.py" "%PUBLIC%\gr_make_avatar.py" >nul
start "" "%ENGINE%\Binaries\Win64\UnrealEditor.exe" "%PROJ%" -ExecCmds="py %PUBLIC:\=/%/gr_make_avatar.py"
echo Unreal is starting. It is finished when Saved\avatar\DONE.txt appears.
pause
