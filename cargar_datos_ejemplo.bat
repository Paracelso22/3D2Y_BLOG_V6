@echo off
chcp 65001 >nul
echo ========================================
echo  CARGAR DATOS DE EJEMPLO - 3D2Y BLOG V4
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
echo ⚠️  ADVERTENCIA: Esto creará datos de ejemplo en la base de datos
echo.
echo ¿Deseas continuar? (S/N)
set /p continuar=

if /i not "%continuar%"=="S" (
    echo.
    echo ❌ Operación cancelada
    pause
    exit /b 0
)

echo.
echo 📦 Cargando datos de ejemplo...
echo.

python manage.py crear_datos_ejemplo

if errorlevel 1 (
    echo.
    echo ❌ ERROR: No se pudieron cargar los datos de ejemplo
    pause
    exit /b 1
)

echo.
echo ========================================
echo  ✅ DATOS CARGADOS EXITOSAMENTE
echo ========================================
echo.
echo Se han creado:
echo   - Categorías de ejemplo
echo   - Posts de ejemplo
echo   - Tags de ejemplo
echo   - Comentarios de ejemplo
echo.
echo Inicia el servidor con: ejecutar.bat
echo.
pause

