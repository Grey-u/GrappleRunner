@echo off
rem 0f_Body_Facts.bat - reads the player character (changes nothing). Close Unreal first.
cd /d "%~dp0.."
"C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor-Cmd.exe" "%CD%\GrappleRunner.uproject" -run=pythonscript -script="%CD%\Scripts\body_facts.py" -unattended -nosplash -log=BodyFacts.log
