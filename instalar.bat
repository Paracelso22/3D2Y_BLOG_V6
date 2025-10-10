@echo off
chcp 65001 >nul
echo ========================================
echo  INSTALADOR 3D2Y BLOG V4
echo ========================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python no está instalado
    echo.
    echo Por favor instala Python 3.8 o superior desde:
    echo https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python encontrado
python --version
echo.

REM Verificar si el entorno virtual existe
if exist "venv\" (
    echo ⚠️  El entorno virtual ya existe
    echo ¿Desea recrearlo? (S/N)
    set /p recrear=
    if /i "%recrear%"=="S" (
        echo 🗑️  Eliminando entorno virtual anterior...
        rmdir /s /q venv
    ) else (
        echo 📦 Usando entorno virtual existente
        goto activar
    )
)

echo.
echo [1/5] Creando entorno virtual...
python -m venv venv
if errorlevel 1 (
    echo ❌ ERROR: No se pudo crear el entorno virtual
    pause
    exit /b 1
)
echo ✅ Entorno virtual creado

:activar
echo.
echo [2/5] Activando entorno virtual...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ❌ ERROR: No se pudo activar el entorno virtual
    pause
    exit /b 1
)
echo ✅ Entorno virtual activado

echo.
echo [3/5] Actualizando pip...
python -m pip install --upgrade pip --quiet
echo ✅ pip actualizado

echo.
echo [4/5] Instalando dependencias...
echo (Esto puede tardar unos minutos)
pip install -r requirements.txt --quiet
if errorlevel 1 (
    echo ❌ ERROR: No se pudieron instalar las dependencias
    pause
    exit /b 1
)
echo ✅ Dependencias instaladas

echo.
echo [5/5] Ejecutando migraciones de base de datos...
python manage.py migrate
if errorlevel 1 (
    echo ⚠️  ADVERTENCIA: Hubo problemas con las migraciones
)
echo ✅ Migraciones completadas

echo.
echo ========================================
echo  ✨ INSTALACIÓN COMPLETADA ✨
echo ========================================
echo.
echo 📋 Próximos pasos:
echo.
echo 1. Crear un superusuario (recomendado):
echo    python manage.py createsuperuser
echo.
echo 2. Cargar datos de ejemplo (opcional):
echo    python manage.py crear_datos_ejemplo
echo.
echo 3. Ejecutar el servidor:
echo    ejecutar.bat
echo.
echo    O manualmente:
echo    python manage.py runserver
echo.
echo ========================================
pause

