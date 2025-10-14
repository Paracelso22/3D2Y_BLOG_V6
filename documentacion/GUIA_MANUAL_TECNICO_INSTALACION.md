# GUÍA PARA MANUAL TÉCNICO DE INSTALACIÓN
## Contenido a incluir en tu documento Word/PDF

---

## SECCIÓN 1: INTRODUCCIÓN

### Subsección 1.1: Propósito del Manual

**Incluir en tu informe:**

Este manual técnico proporciona instrucciones detalladas para la instalación del sistema 3D2Y Blog V4 en diferentes entornos (desarrollo, pruebas y producción). Está dirigido a administradores de sistemas, desarrolladores y personal técnico responsable del despliegue de la aplicación.

### Subsección 1.2: Alcance

**Alcance del manual:**
- Instalación en entornos Windows, Linux y macOS
- Configuración de base de datos
- Instalación de dependencias
- Configuración de variables de entorno
- Verificación de la instalación

---

## SECCIÓN 2: REQUISITOS DEL SISTEMA

### Subsección 2.1: Requisitos de Hardware

**Incluir tabla:**

| Componente | Mínimo | Recomendado |
|------------|---------|-------------|
| Procesador | Intel Core i3 o equivalente | Intel Core i5 o superior |
| RAM | 2 GB | 4 GB o más |
| Disco Duro | 500 MB libres | 2 GB libres |
| Conexión a Internet | Requerida para instalación | Banda ancha |

### Subsección 2.2: Requisitos de Software

**Sistema Operativo:**
- Windows 10/11 (64 bits)
- Linux Ubuntu 20.04 LTS o superior
- macOS 10.15 (Catalina) o superior

**Software Requerido:**

| Software | Versión Mínima | Versión Recomendada | Propósito |
|----------|----------------|---------------------|-----------|
| Python | 3.8 | 3.10 o superior | Lenguaje de programación |
| pip | 20.0 | Última versión | Gestor de paquetes |
| Git | 2.25 | Última versión | Control de versiones |
| Navegador Web | Cualquiera | Chrome/Firefox/Edge | Acceso al sistema |

**Software Opcional:**
- PostgreSQL 12+ (para producción)
- Redis 6+ (para cache, opcional)
- Nginx 1.18+ (para producción)

---

## SECCIÓN 3: INSTALACIÓN EN WINDOWS

### Subsección 3.1: Instalación de Python

**Paso 1: Descargar Python**
1. Ir a https://www.python.org/downloads/
2. Descargar Python 3.10.x o superior para Windows
3. Ejecutar el instalador

**Paso 2: Configurar Python**
1. Marcar "Add Python to PATH"
2. Seleccionar "Install Now"
3. Esperar a que finalice la instalación

**Paso 3: Verificar Instalación**
```cmd
python --version
pip --version
```

### Subsección 3.2: Instalación del Proyecto

**Método 1: Instalación Automática con Scripts**

**Paso 1: Clonar el repositorio**
```cmd
git clone https://github.com/Paracelso22/3D2Y-BLOG-V4.git
cd 3D2Y-BLOG-V4
```

**Paso 2: Ejecutar instalador automático**
```cmd
instalar.bat
```

El script automáticamente:
- Crea el entorno virtual
- Instala las dependencias
- Ejecuta las migraciones

**Paso 3: Crear superusuario**
```cmd
crear_superusuario.bat
```
Ingresar:
- Username: admin
- Email: admin@example.com
- Password: [contraseña segura]

**Paso 4: (Opcional) Cargar datos de ejemplo**
```cmd
cargar_datos_ejemplo.bat
```

**Paso 5: Iniciar el servidor**
```cmd
ejecutar.bat
```

**Método 2: Instalación Manual**

**Paso 1: Clonar repositorio**
```cmd
git clone https://github.com/Paracelso22/3D2Y-BLOG-V4.git
cd 3D2Y-BLOG-V4
```

**Paso 2: Crear entorno virtual**
```cmd
python -m venv venv
```

**Paso 3: Activar entorno virtual**
```cmd
venv\Scripts\activate
```

**Paso 4: Instalar dependencias**
```cmd
pip install -r requirements.txt
```

**Paso 5: Configurar variables de entorno**
```cmd
copy env.example .env
notepad .env
```
Editar variables según tu configuración.

**Paso 6: Ejecutar migraciones**
```cmd
python manage.py migrate
```

**Paso 7: Crear superusuario**
```cmd
python manage.py createsuperuser
```

**Paso 8: Iniciar servidor**
```cmd
python manage.py runserver
```

**Paso 9: Verificar instalación**
Abrir navegador en: http://127.0.0.1:8000/

---

## SECCIÓN 4: INSTALACIÓN EN LINUX

### Subsección 4.1: Instalación de Dependencias

**Paso 1: Actualizar sistema**
```bash
sudo apt update
sudo apt upgrade -y
```

**Paso 2: Instalar Python y pip**
```bash
sudo apt install python3 python3-pip python3-venv git -y
```

**Paso 3: Verificar instalación**
```bash
python3 --version
pip3 --version
```

### Subsección 4.2: Instalación del Proyecto

**Paso 1: Clonar repositorio**
```bash
git clone https://github.com/Paracelso22/3D2Y-BLOG-V4.git
cd 3D2Y-BLOG-V4
```

**Paso 2: Crear entorno virtual**
```bash
python3 -m venv venv
```

**Paso 3: Activar entorno virtual**
```bash
source venv/bin/activate
```

**Paso 4: Instalar dependencias**
```bash
pip install -r requirements.txt
```

**Paso 5: Configurar variables de entorno**
```bash
cp env.example .env
nano .env
```

**Paso 6: Ejecutar migraciones**
```bash
python manage.py migrate
```

**Paso 7: Crear superusuario**
```bash
python manage.py createsuperuser
```

**Paso 8: Iniciar servidor**
```bash
python manage.py runserver 0.0.0.0:8000
```

---

## SECCIÓN 5: CONFIGURACIÓN DE BASE DE DATOS

### Subsección 5.1: SQLite (Desarrollo)

**Configuración por Defecto:**
- SQLite ya viene incluido con Python
- No requiere instalación adicional
- Archivo: db.sqlite3
- Ubicación: Raíz del proyecto

**Ventajas:**
- Fácil de configurar
- No requiere servidor separado
- Ideal para desarrollo

**Desventajas:**
- No recomendado para producción
- Limitaciones de concurrencia

### Subsección 5.2: PostgreSQL (Producción)

**Paso 1: Instalar PostgreSQL**

**Windows:**
```
Descargar de https://www.postgresql.org/download/windows/
Ejecutar instalador
```

**Linux:**
```bash
sudo apt install postgresql postgresql-contrib -y
```

**Paso 2: Crear base de datos**
```bash
sudo -u postgres psql
CREATE DATABASE blog3d2y;
CREATE USER blog_user WITH PASSWORD 'password_seguro';
ALTER ROLE blog_user SET client_encoding TO 'utf8';
ALTER ROLE blog_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE blog_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE blog3d2y TO blog_user;
\q
```

**Paso 3: Instalar driver de Python**
```bash
pip install psycopg2-binary
```

**Paso 4: Configurar en .env**
```env
DB_ENGINE=django.db.backends.postgresql
DB_NAME=blog3d2y
DB_USER=blog_user
DB_PASSWORD=password_seguro
DB_HOST=localhost
DB_PORT=5432
```

---

## SECCIÓN 6: CONFIGURACIÓN DE VARIABLES DE ENTORNO

### Subsección 6.1: Archivo .env

**Crear archivo .env en la raíz del proyecto:**

```env
# Entorno
DJANGO_ENVIRONMENT=development

# Seguridad
SECRET_KEY=django-insecure-cambiar-en-produccion-abc123xyz
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Base de Datos (SQLite - desarrollo)
# No requiere configuración adicional

# Base de Datos (PostgreSQL - producción)
# DB_ENGINE=django.db.backends.postgresql
# DB_NAME=blog3d2y
# DB_USER=blog_user
# DB_PASSWORD=tu_password_seguro
# DB_HOST=localhost
# DB_PORT=5432

# Email (opcional)
# EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
# EMAIL_HOST=smtp.gmail.com
# EMAIL_PORT=587
# EMAIL_USE_TLS=True
# EMAIL_HOST_USER=tu_email@gmail.com
# EMAIL_HOST_PASSWORD=tu_app_password
```

### Subsección 6.2: Variables Importantes

| Variable | Descripción | Valores | Obligatorio |
|----------|-------------|---------|-------------|
| DJANGO_ENVIRONMENT | Entorno de ejecución | development/production | Sí |
| SECRET_KEY | Clave secreta de Django | String aleatorio largo | Sí |
| DEBUG | Modo debug | True/False | Sí |
| ALLOWED_HOSTS | Hosts permitidos | localhost,domain.com | Sí |
| DB_* | Configuración BD | Varios | No (SQLite por defecto) |

---

## SECCIÓN 7: VERIFICACIÓN DE LA INSTALACIÓN

### Subsección 7.1: Checklist de Verificación

**Incluir tabla de verificación:**

| Elemento | Comando de Verificación | Resultado Esperado | Estado |
|----------|------------------------|--------------------|--------|
| Python instalado | `python --version` | Python 3.8+ | ✓ |
| pip instalado | `pip --version` | pip 20.0+ | ✓ |
| Git instalado | `git --version` | git 2.25+ | ✓ |
| Entorno virtual creado | Existe carpeta venv/ | Carpeta presente | ✓ |
| Dependencias instaladas | `pip list` | Lista de paquetes | ✓ |
| Migraciones ejecutadas | `python manage.py showmigrations` | [X] en todas | ✓ |
| Superusuario creado | Intentar login en /admin/ | Login exitoso | ✓ |
| Servidor inicia | `python manage.py runserver` | No errores | ✓ |
| Página carga | Abrir http://127.0.0.1:8000/ | Página visible | ✓ |

### Subsección 7.2: Pruebas de Funcionalidad Básica

**Test 1: Acceso al Sistema**
1. Abrir navegador
2. Ir a http://127.0.0.1:8000/
3. Verificar que la página principal carga correctamente

**Test 2: Panel Administrativo**
1. Ir a http://127.0.0.1:8000/admin/
2. Ingresar credenciales de superusuario
3. Verificar acceso al panel

**Test 3: API REST**
1. Ir a http://127.0.0.1:8000/api/
2. Verificar que la API responde
3. Probar endpoint: http://127.0.0.1:8000/api/posts/

**Test 4: Documentación Swagger**
1. Ir a http://127.0.0.1:8000/api/swagger/
2. Verificar que la documentación carga
3. Probar un endpoint desde Swagger

---

## SECCIÓN 8: SOLUCIÓN DE PROBLEMAS

### Subsección 8.1: Problemas Comunes

**Problema 1: Python no reconocido**
- **Síntoma:** "python' no se reconoce como un comando interno"
- **Causa:** Python no está en el PATH
- **Solución:** 
  1. Reinstalar Python marcando "Add to PATH"
  2. O agregar manualmente al PATH del sistema

**Problema 2: Error al instalar dependencias**
- **Síntoma:** Error al ejecutar pip install
- **Causa:** Versión antigua de pip o falta compilador C++
- **Solución:**
  ```cmd
  python -m pip install --upgrade pip
  # Windows: Instalar Visual C++ Build Tools
  ```

**Problema 3: Error de migraciones**
- **Síntoma:** "No migrations to apply" o errores en migrate
- **Causa:** Base de datos corrupta o migraciones inconsistentes
- **Solución:**
  ```cmd
  # Eliminar db.sqlite3
  del db.sqlite3
  # Ejecutar migraciones nuevamente
  python manage.py migrate
  ```

**Problema 4: Puerto 8000 en uso**
- **Síntoma:** "Error: That port is already in use"
- **Causa:** Otro proceso usa el puerto 8000
- **Solución:**
  ```cmd
  # Usar otro puerto
  python manage.py runserver 8080
  ```

**Problema 5: ModuleNotFoundError**
- **Síntoma:** "ModuleNotFoundError: No module named 'rest_framework'"
- **Causa:** Entorno virtual no activado o dependencias no instaladas
- **Solución:**
  ```cmd
  venv\Scripts\activate
  pip install -r requirements.txt
  ```

---

## SECCIÓN 9: MANTENIMIENTO POST-INSTALACIÓN

### Subsección 9.1: Actualización del Sistema

**Actualizar desde Git:**
```bash
git pull origin main
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
```

### Subsección 9.2: Backup de Base de Datos

**SQLite:**
```bash
# Backup
copy db.sqlite3 backup_db.sqlite3

# Restaurar
copy backup_db.sqlite3 db.sqlite3
```

**PostgreSQL:**
```bash
# Backup
pg_dump -U blog_user blog3d2y > backup.sql

# Restaurar
psql -U blog_user blog3d2y < backup.sql
```

---

## SECCIÓN 10: CONTACTO Y SOPORTE

**Para soporte técnico:**
- Documentación: Consultar README.md del proyecto
- Repositorio: https://github.com/Paracelso22/3D2Y-BLOG-V4
- Issues: Reportar en GitHub Issues

---

**Versión del Manual:** 1.0  
**Fecha:** Octubre 2025  
**Última Actualización:** [Fecha actual]


