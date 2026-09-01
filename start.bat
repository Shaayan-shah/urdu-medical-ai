@echo off
title Urdu Medical AI Platform
echo ========================================================
echo        Starting Urdu Medical AI Platform
echo ========================================================
echo.
echo [*] Launching Interactive Clinical Dashboard...
set PYTHONIOENCODING=utf-8
python -m streamlit run standalone_app\streamlit_app.py
pause
