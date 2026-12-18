@echo off
chcp 65001 >nul
title Приём накладных
if not exist .env (
  echo [Ошибка] Нет файла .env — скопируйте .env.example в .env и заполните.
  pause
  exit /b 1
)
if not exist .venv (
  echo Создаю виртуальное окружение...
  python -m venv .venv
)
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
python run.py
pause
