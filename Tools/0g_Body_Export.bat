@echo off
rem 0g_Body_Export.bat - saves a 3D copy of the player character (changes nothing). Close Unreal first.
cd /d "%~dp0.."
"C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor-Cmd.exe" "%CD%\GrappleRunner.uproject" -run=pythonscript -script="%CD%\Scripts\body_export.py" -unattended -nosplash -log=BodyExport.log -AllowCommandletRendering
