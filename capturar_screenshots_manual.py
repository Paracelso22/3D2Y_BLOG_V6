#!/usr/bin/env python3
"""
Script para guiar la captura manual de screenshots del proyecto 3D2Y Blog MVP V3
No requiere dependencias externas - solo guía al usuario
"""

import os
import time
import webbrowser
import subprocess
import sys

def print_header():
    """Imprimir encabezado del script"""
    print("=" * 60)
    print("📸 CAPTURA MANUAL DE SCREENSHOTS - 3D2Y BLOG MVP V3")
    print("=" * 60)
    print()

def create_screenshots_directory():
    """Crear directorio para screenshots"""
    screenshots_dir = "screenshots"
    if not os.path.exists(screenshots_dir):
        os.makedirs(screenshots_dir)
        print(f"✅ Directorio {screenshots_dir} creado")
    else:
        print(f"✅ Directorio {screenshots_dir} ya existe")
    return screenshots_dir

def check_server():
    """Verificar si el servidor está corriendo"""
    print("🔍 Verificando si el servidor está corriendo...")
    try:
        import requests
        response = requests.get("http://localhost:8000", timeout=5)
        if response.status_code == 200:
            print("✅ Servidor está corriendo en http://localhost:8000")
            return True
        else:
            print("⚠️ Servidor responde pero con código:", response.status_code)
            return False
    except ImportError:
        print("⚠️ Módulo 'requests' no disponible, saltando verificación")
        return True
    except Exception as e:
        print(f"❌ Error al verificar servidor: {e}")
        return False

def open_url_in_browser(url, description):
    """Abrir URL en el navegador"""
    print(f"\n🌐 Abriendo: {url}")
    print(f"📝 Descripción: {description}")
    print("💡 Captura un screenshot de esta página y guárdalo en la carpeta 'screenshots'")
    
    try:
        webbrowser.open(url)
        print("✅ URL abierta en el navegador")
    except Exception as e:
        print(f"❌ Error al abrir URL: {e}")
        print(f"💡 Abre manualmente: {url}")

def wait_for_user():
    """Esperar confirmación del usuario"""
    input("\n⏸️ Presiona ENTER cuando hayas capturado el screenshot...")

def create_screenshot_guide():
    """Crear guía de screenshots"""
    screenshots_dir = create_screenshots_directory()
    
    # Lista de screenshots a capturar
    screenshots_to_capture = [
        {
            "url": "http://localhost:8000/",
            "filename": "01_home_page.png",
            "description": "Página principal con posts destacados y navegación"
        },
        {
            "url": "http://localhost:8000/login/",
            "filename": "02_login_page.png",
            "description": "Formulario de autenticación"
        },
        {
            "url": "http://localhost:8000/admin/",
            "filename": "03_admin_dashboard.png",
            "description": "Panel de administración de Django"
        },
        {
            "url": "http://localhost:8000/admin/blog_posts/post/add/",
            "filename": "04_create_post.png",
            "description": "Formulario para crear nuevos posts"
        },
        {
            "url": "http://localhost:8000/posts/",
            "filename": "05_posts_list.png",
            "description": "Lista de todos los posts"
        },
        {
            "url": "http://localhost:8000/api/schema/swagger-ui/",
            "filename": "06_api_documentation.png",
            "description": "Documentación de la API REST con Swagger"
        },
        {
            "url": "http://localhost:8000/about/",
            "filename": "07_about_page.png",
            "description": "Página Acerca de"
        }
    ]
    
    print(f"🎯 Se van a capturar {len(screenshots_to_capture)} screenshots")
    print("📁 Los screenshots se guardarán en:", screenshots_dir)
    print()
    
    # Verificar servidor
    if not check_server():
        print("\n⚠️ ADVERTENCIA: El servidor no parece estar corriendo")
        print("💡 Asegúrate de ejecutar: python manage.py runserver 0.0.0.0:8000")
        response = input("¿Continuar de todas formas? (s/n): ")
        if response.lower() != 's':
            print("❌ Proceso cancelado")
            return
    
    print("\n" + "=" * 60)
    print("🚀 INICIANDO CAPTURA DE SCREENSHOTS")
    print("=" * 60)
    
    successful_captures = 0
    
    for i, screenshot in enumerate(screenshots_to_capture, 1):
        print(f"\n📸 [{i}/{len(screenshots_to_capture)}] {screenshot['description']}")
        print("-" * 50)
        
        # Abrir URL
        open_url_in_browser(screenshot['url'], screenshot['description'])
        
        # Instrucciones específicas
        print(f"\n📋 INSTRUCCIONES:")
        print(f"1. Asegúrate de que la página esté completamente cargada")
        print(f"2. Captura un screenshot de toda la página")
        print(f"3. Guarda el archivo como: {screenshot['filename']}")
        print(f"4. Colócalo en la carpeta: {screenshots_dir}/")
        
        # Esperar confirmación
        wait_for_user()
        
        # Verificar si el archivo existe
        file_path = os.path.join(screenshots_dir, screenshot['filename'])
        if os.path.exists(file_path):
            print(f"✅ Screenshot guardado: {file_path}")
            successful_captures += 1
        else:
            print(f"⚠️ No se encontró el archivo: {file_path}")
            print("💡 Asegúrate de guardar el screenshot con el nombre correcto")
    
    # Resumen final
    print("\n" + "=" * 60)
    print("📊 RESUMEN DE CAPTURA")
    print("=" * 60)
    print(f"✅ Screenshots capturados: {successful_captures}/{len(screenshots_to_capture)}")
    
    if successful_captures == len(screenshots_to_capture):
        print("🎉 ¡Todos los screenshots se capturaron exitosamente!")
    else:
        print("⚠️ Algunos screenshots no se pudieron capturar")
    
    # Crear archivo de índice
    create_index_file(screenshots_dir, successful_captures, len(screenshots_to_capture))

def create_index_file(screenshots_dir, successful_captures, total_captures):
    """Crear archivo índice con los screenshots"""
    index_content = f"""# 📸 SCREENSHOTS DEL PROYECTO 3D2Y BLOG MVP V3

## 🖼️ Galería de Imágenes

### 1. Página Principal
![Home Page](01_home_page.png)
- **URL**: http://localhost:8000/
- **Descripción**: Página principal con posts destacados, categorías y navegación principal

### 2. Página de Login
![Login Page](02_login_page.png)
- **URL**: http://localhost:8000/login/
- **Descripción**: Formulario de autenticación con validación de campos

### 3. Dashboard de Administrador
![Admin Dashboard](03_admin_dashboard.png)
- **URL**: http://localhost:8000/admin/
- **Descripción**: Panel de administración con estadísticas y gestión de contenido

### 4. Creación de Posts
![Create Post](04_create_post.png)
- **URL**: http://localhost:8000/admin/blog_posts/post/add/
- **Descripción**: Formulario para crear nuevos posts con editor de texto enriquecido

### 5. Lista de Posts
![Posts List](05_posts_list.png)
- **URL**: http://localhost:8000/posts/
- **Descripción**: Vista de todos los posts con filtros y paginación

### 6. Documentación de la API
![API Documentation](06_api_documentation.png)
- **URL**: http://localhost:8000/api/schema/swagger-ui/
- **Descripción**: Documentación interactiva de la API REST con Swagger

### 7. Página Acerca de
![About Page](07_about_page.png)
- **URL**: http://localhost:8000/about/
- **Descripción**: Página de información sobre el proyecto

## 📋 Información Técnica

- **Resolución**: 1920x1080 (recomendado)
- **Navegador**: Cualquier navegador moderno
- **Fecha de captura**: {time.strftime('%Y-%m-%d %H:%M:%S')}
- **Proyecto**: 3D2Y Blog MVP V3
- **Screenshots capturados**: {successful_captures}/{total_captures}

## 🔗 Enlaces Útiles

- **Repositorio**: https://github.com/Paracelso22/3D2Y_BLOG_V3
- **Documentación**: PRESENTACION_PROYECTO.md
- **API Docs**: http://localhost:8000/api/schema/swagger-ui/

## 📝 Notas

- Los screenshots fueron capturados manualmente
- Asegúrate de que el servidor esté corriendo para ver las páginas
- Para la presentación, usa estos screenshots junto con la documentación

---
*Screenshots generados manualmente para la presentación del proyecto*
"""
    
    index_path = os.path.join(screenshots_dir, "README.md")
    with open(index_path, 'w', encoding='utf-8') as f:
        f.write(index_content)
    
    print(f"✅ Archivo índice creado: {index_path}")

def show_help():
    """Mostrar ayuda"""
    print("""
📸 CAPTURA MANUAL DE SCREENSHOTS - AYUDA

USO:
    python capturar_screenshots_manual.py

DESCRIPCIÓN:
    Este script te guía paso a paso para capturar screenshots
    manualmente del proyecto 3D2Y Blog MVP V3.

REQUISITOS:
    - Servidor Django corriendo en http://localhost:8000
    - Navegador web
    - Herramienta de captura de pantalla

PROCESO:
    1. El script abrirá cada URL en tu navegador
    2. Captura un screenshot de cada página
    3. Guarda los archivos con los nombres sugeridos
    4. Colócalos en la carpeta 'screenshots/'

COMANDOS ÚTILES:
    # Iniciar servidor
    python manage.py runserver 0.0.0.0:8000
    
    # Ejecutar este script
    python capturar_screenshots_manual.py

HERRAMIENTAS DE CAPTURA:
    - Windows: Snipping Tool, Print Screen
    - Mac: Screenshot (Cmd+Shift+4)
    - Linux: Screenshot, Flameshot
    - Navegador: F12 -> Developer Tools -> Screenshot
""")

def main():
    """Función principal"""
    print_header()
    
    # Verificar argumentos
    if len(sys.argv) > 1 and sys.argv[1] in ['-h', '--help', 'help']:
        show_help()
        return
    
    print("🎯 Este script te guiará para capturar screenshots manualmente")
    print("💡 Asegúrate de tener el servidor corriendo antes de comenzar")
    print()
    
    # Confirmar inicio
    response = input("¿Comenzar la captura de screenshots? (s/n): ")
    if response.lower() != 's':
        print("❌ Proceso cancelado")
        return
    
    # Iniciar proceso
    try:
        create_screenshot_guide()
        print("\n🎉 ¡Proceso completado!")
        print("📁 Revisa la carpeta 'screenshots/' para ver tus capturas")
        print("📄 Lee el archivo 'screenshots/README.md' para la galería")
    except KeyboardInterrupt:
        print("\n⏹️ Proceso interrumpido por el usuario")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")

if __name__ == "__main__":
    main()









