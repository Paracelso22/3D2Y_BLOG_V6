@echo off
chcp 65001 >nul
echo ========================================
echo  CREAR SUPERUSUARIO - 3D2Y BLOG V4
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
echo 📝 A continuación, ingresa los datos del superusuario:
echo.

python manage.py createsuperuser

echo.
echo ========================================
echo  ✅ PROCESO COMPLETADO
echo ========================================
echo.
echo Ahora puedes acceder al panel admin en:
echo http://127.0.0.1:8000/admin/
echo.
pause

