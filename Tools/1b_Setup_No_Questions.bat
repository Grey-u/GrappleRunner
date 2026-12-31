@echo off
rem The same as file 1, but it answers yes to every install. Claude runs this one when Grey asks.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0setup_avatar_tools.ps1" -Yes
