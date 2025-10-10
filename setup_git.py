#!/usr/bin/env python3
"""
Script para configurar Git y hacer el commit inicial del proyecto API
"""

import os
import subprocess
import sys
from datetime import datetime

def run_command(command, cwd=None):
    """Ejecuta un comando y retorna el resultado"""
    try:
        result = subprocess.run(
            command, 
            shell=True, 
            cwd=cwd, 
            capture_output=True, 
            text=True, 
            check=True
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"Error ejecutando comando: {command}")
        print(f"Error: {e.stderr}")
        return None

def setup_git():
    """Configura Git y hace el commit inicial"""
    print("🚀 Configurando Git para el proyecto API...")
    
    # Verificar si Git está instalado
    if not run_command("git --version"):
        print("❌ Git no está instalado. Por favor instala Git primero.")
        return False
    
    # Inicializar repositorio Git
    if not os.path.exists(".git"):
        print("📁 Inicializando repositorio Git...")
        if not run_command("git init"):
            print("❌ Error inicializando Git")
            return False
    else:
        print("✅ Repositorio Git ya existe")
    
    # Configurar usuario Git (si no está configurado)
    user_name = run_command("git config user.name")
    user_email = run_command("git config user.email")
    
    if not user_name or not user_email:
        print("👤 Configurando usuario Git...")
        print("Por favor ingresa tu información:")
        
        if not user_name:
            name = input("Nombre completo: ").strip()
            if name:
                run_command(f'git config user.name "{name}"')
        
        if not user_email:
            email = input("Email: ").strip()
            if email:
                run_command(f'git config user.email "{email}"')
    
    # Agregar archivos al staging
    print("📦 Agregando archivos al staging...")
    if not run_command("git add ."):
        print("❌ Error agregando archivos")
        return False
    
    # Verificar si hay cambios para commit
    status = run_command("git status --porcelain")
    if not status:
        print("✅ No hay cambios para commit")
        return True
    
    # Hacer commit inicial
    print("💾 Haciendo commit inicial...")
    commit_message = f"""🚀 API REST 3D2Y Blog MVP V3

✨ Características implementadas:
- API REST completa con Django REST Framework
- CRUD para Posts, Categorías, Tags, Recursos y Comentarios
- Documentación automática con Swagger/OpenAPI
- Filtrado, búsqueda y paginación
- Autenticación por sesión y básica
- Pruebas unitarias completas
- CORS configurado para desarrollo

📚 Documentación:
- API_DOCUMENTATION.md: Documentación completa de la API
- API_README.md: Guía de instalación y uso
- Swagger UI: /api/swagger/
- ReDoc: /api/redoc/

🔧 Tecnologías:
- Django 5.2.5
- Django REST Framework 3.15.2
- drf-spectacular 0.28.0
- django-filter 24.1
- django-cors-headers 4.5.0

📅 Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"""
    
    if not run_command(f'git commit -m "{commit_message}"'):
        print("❌ Error haciendo commit")
        return False
    
    print("✅ Commit inicial realizado exitosamente!")
    
    # Mostrar información del commit
    commit_hash = run_command("git log --oneline -1")
    if commit_hash:
        print(f"📝 Commit: {commit_hash}")
    
    return True

def create_gitignore():
    """Crea o actualiza el archivo .gitignore"""
    gitignore_content = """# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# C distribution / packaging
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
pip-wheel-metadata/
share/python-wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# PyInstaller
#  Usually these files are written by a python script from a template
#  before PyInstaller builds the exe, so as to inject date/other infos into it.
*.manifest
*.spec

# Installer logs
pip-log.txt
pip-delete-this-directory.txt

# Unit test / coverage reports
htmlcov/
.tox/
.nox/
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
*.py,cover
.hypothesis/
.pytest_cache/

# Translations
*.mo
*.pot

# Django stuff:
*.log
local_settings.py
db.sqlite3
db.sqlite3-journal

# Flask stuff:
instance/
.webassets-cache

# Scrapy stuff:
.scrapy

# Sphinx documentation
docs/_build/

# PyBuilder
target/

# Jupyter Notebook
.ipynb_checkpoints

# IPython
profile_default/
ipython_config.py

# pyenv
.python-version

# pipenv
#   According to pypa/pipenv#598, it is recommended to include Pipfile.lock in version control.
#   However, in case of collaboration, if having platform-specific dependencies or dependencies
#   having no cross-platform support, pipenv may install dependencies that don't work, or not
#   install all needed dependencies.
#Pipfile.lock

# PEP 582; used by e.g. github.com/David-OConnor/pyflow
__pypackages__/

# Celery stuff
celerybeat-schedule
celerybeat.pid

# SageMath parsed files
*.sage.py

# Environments
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# Spyder project settings
.spyderproject
.spyproject

# Rope project settings
.ropeproject

# mkdocs documentation
/site

# mypy
.mypy_cache/
.dmypy.json
dmypy.json

# Pyre type checker
.pyre/

# Django
*.log
local_settings.py
db.sqlite3
db.sqlite3-journal

# Media files
media/

# Static files
staticfiles/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Backup files
*.bak
*.backup
*.tmp

# Environment variables
.env.local
.env.production
.env.staging

# Database
*.db
*.sqlite

# Logs
logs/
*.log

# Temporary files
temp/
tmp/
"""
    
    with open(".gitignore", "w", encoding="utf-8") as f:
        f.write(gitignore_content)
    
    print("✅ Archivo .gitignore creado/actualizado")

def main():
    """Función principal"""
    print("🎯 Configurando proyecto API 3D2Y Blog MVP V3")
    print("=" * 50)
    
    # Crear/actualizar .gitignore
    create_gitignore()
    
    # Configurar Git
    if setup_git():
        print("\n🎉 ¡Proyecto configurado exitosamente!")
        print("\n📋 Próximos pasos:")
        print("1. Ejecutar: python manage.py migrate")
        print("2. Ejecutar: python manage.py runserver")
        print("3. Visitar: http://localhost:8000/api/swagger/")
        print("4. Crear un repositorio remoto en GitHub/GitLab")
        print("5. Agregar el remoto: git remote add origin <url>")
        print("6. Subir cambios: git push -u origin main")
    else:
        print("\n❌ Error configurando el proyecto")
        sys.exit(1)

if __name__ == "__main__":
    main()













