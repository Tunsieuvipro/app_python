@echo off
:: Xóa cache Python cũ để tránh lỗi import
for /d /r . %%d in (__pycache__) do @if exist "%%d" rd /s /q "%%d"

:: Chạy ứng dụng
python -m app.main

pause
