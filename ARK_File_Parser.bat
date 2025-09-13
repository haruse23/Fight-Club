@echo off
for %%F in (%*) do (
    python "%~dp0ARK_File_Parser.py" "%%~F"
)
pause
