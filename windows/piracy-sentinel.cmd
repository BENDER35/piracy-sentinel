@echo off
rem Lanzador Windows para Piracy Sentinel · Centinela de Piratería (delega en el .ps1 de esta carpeta)
setlocal
powershell -ExecutionPolicy Bypass -File "%~dp0piracy-sentinel.ps1" %*
exit /b %ERRORLEVEL%
