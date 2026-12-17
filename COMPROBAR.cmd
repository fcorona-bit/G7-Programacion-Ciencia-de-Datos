@echo off
cd /d "%~dp0"
python ejecutar.py
if errorlevel 1 echo Revise el error anterior. Abra este archivo desde el entorno de Python que utiliza para Jupyter.
pause
