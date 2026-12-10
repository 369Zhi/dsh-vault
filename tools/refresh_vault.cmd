@echo off
REM 计划任务入口：调 Python 刷新 vault（生成 → 校验 → git 提交/推送）
set "PY=%LOCALAPPDATA%\Microsoft\WindowsApps\python3.exe"
if not exist "%PY%" set "PY=%LOCALAPPDATA%\Programs\Python\Python313\python.exe"
"%PY%" "D:\warehouse\Zhi369--warehouse\tools\refresh_vault.py"
exit /b %ERRORLEVEL%