@echo off
chcp 65001 >nul
cls
echo ========================================
echo  SERVIDOR 3D2Y BLOG V4
echo ========================================
echo.

REM Verificar si existe el entorno virtual
if not exist "venv\" (
    echo ❌ ERROR: No se encontró el entorno virtual
    echo.
    echo Por favor ejecuta primero: instalar.bat
    echo.
    pause
    exit /b 1
)

echo 🔄 Activando entorno virtual...
call venv\Scripts\activate.bat

echo.
echo ========================================
echo  ✅ SERVIDOR INICIADO
echo ========================================
echo.
echo 🌐 Accede a la aplicación en:
echo    http://127.0.0.1:8000/
echo.
echo 👤 Panel de administración:
echo    http://127.0.0.1:8000/admin/
echo.
echo 📡 API REST:
echo    http://127.0.0.1:8000/api/
echo.
echo 📚 Documentación API (Swagger):
echo    http://127.0.0.1:8000/api/swagger/
echo.
echo ⚠️  Presiona Ctrl+C para detener el servidor
echo ========================================
echo.

python manage.py runserver

