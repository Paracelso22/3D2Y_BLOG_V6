@echo off
chcp 65001 >nul
echo ========================================
echo  EJECUTAR PRUEBAS - 3D2Y BLOG V4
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
echo 🧪 Ejecutando suite de pruebas...
echo.

python manage.py test apps.api --verbosity=2

echo.
echo ========================================
echo  ✅ PRUEBAS COMPLETADAS
echo ========================================
echo.
pause

