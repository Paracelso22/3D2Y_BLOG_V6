#!/usr/bin/env python3
"""
Script para capturar screenshots automáticamente del proyecto 3D2Y Blog MVP V3
Requiere: pip install selenium pillow
"""

import os
import time
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from PIL import Image
import io

class ScreenshotCapture:
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
        self.screenshots_dir = "screenshots"
        self.setup_driver()
        self.create_screenshots_directory()
    
    def setup_driver(self):
        """Configurar el driver de Chrome"""
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # Ejecutar en segundo plano
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        
        try:
            self.driver = webdriver.Chrome(options=chrome_options)
            print("✅ Driver de Chrome configurado correctamente")
        except Exception as e:
            print(f"❌ Error al configurar Chrome driver: {e}")
            print("💡 Asegúrate de tener Chrome instalado y chromedriver en el PATH")
            self.driver = None
    
    def create_screenshots_directory(self):
        """Crear directorio para screenshots"""
        if not os.path.exists(self.screenshots_dir):
            os.makedirs(self.screenshots_dir)
            print(f"✅ Directorio {self.screenshots_dir} creado")
    
    def wait_for_server(self):
        """Esperar a que el servidor esté disponible"""
        print("🔄 Esperando a que el servidor esté disponible...")
        max_attempts = 30
        for attempt in range(max_attempts):
            try:
                response = requests.get(self.base_url, timeout=5)
                if response.status_code == 200:
                    print("✅ Servidor disponible")
                    return True
            except requests.exceptions.RequestException:
                pass
            
            time.sleep(2)
            print(f"⏳ Intento {attempt + 1}/{max_attempts}...")
        
        print("❌ No se pudo conectar al servidor")
        return False
    
    def capture_screenshot(self, url, filename, description=""):
        """Capturar screenshot de una URL específica"""
        if not self.driver:
            print("❌ Driver no disponible")
            return False
        
        try:
            full_url = f"{self.base_url}{url}"
            print(f"📸 Capturando: {full_url}")
            
            self.driver.get(full_url)
            
            # Esperar a que la página cargue
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            
            # Scroll para cargar contenido lazy
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
            self.driver.execute_script("window.scrollTo(0, 0);")
            time.sleep(1)
            
            # Capturar screenshot
            screenshot_path = os.path.join(self.screenshots_dir, filename)
            self.driver.save_screenshot(screenshot_path)
            
            print(f"✅ Screenshot guardado: {screenshot_path}")
            
            # Crear archivo de descripción
            if description:
                desc_path = screenshot_path.replace('.png', '_desc.txt')
                with open(desc_path, 'w', encoding='utf-8') as f:
                    f.write(f"URL: {full_url}\n")
                    f.write(f"Descripción: {description}\n")
                    f.write(f"Fecha: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            
            return True
            
        except Exception as e:
            print(f"❌ Error al capturar {url}: {e}")
            return False
    
    def capture_all_screenshots(self):
        """Capturar todos los screenshots del proyecto"""
        if not self.wait_for_server():
            return False
        
        screenshots_to_capture = [
            {
                "url": "/",
                "filename": "01_home_page.png",
                "description": "Página principal con posts destacados y navegación"
            },
            {
                "url": "/login/",
                "filename": "02_login_page.png",
                "description": "Formulario de autenticación"
            },
            {
                "url": "/admin/",
                "filename": "03_admin_dashboard.png",
                "description": "Panel de administración de Django"
            },
            {
                "url": "/admin/blog_posts/post/add/",
                "filename": "04_create_post.png",
                "description": "Formulario para crear nuevos posts"
            },
            {
                "url": "/posts/",
                "filename": "05_posts_list.png",
                "description": "Lista de todos los posts"
            },
            {
                "url": "/api/schema/swagger-ui/",
                "filename": "06_api_documentation.png",
                "description": "Documentación de la API REST con Swagger"
            },
            {
                "url": "/about/",
                "filename": "07_about_page.png",
                "description": "Página Acerca de"
            }
        ]
        
        successful_captures = 0
        total_captures = len(screenshots_to_capture)
        
        print(f"\n🎯 Iniciando captura de {total_captures} screenshots...\n")
        
        for i, screenshot in enumerate(screenshots_to_capture, 1):
            print(f"📸 [{i}/{total_captures}] {screenshot['description']}")
            
            if self.capture_screenshot(
                screenshot['url'], 
                screenshot['filename'], 
                screenshot['description']
            ):
                successful_captures += 1
            
            time.sleep(2)  # Pausa entre capturas
        
        print(f"\n📊 Resumen: {successful_captures}/{total_captures} screenshots capturados exitosamente")
        
        if successful_captures == total_captures:
            print("🎉 ¡Todos los screenshots se capturaron correctamente!")
        else:
            print("⚠️ Algunos screenshots no se pudieron capturar")
        
        return successful_captures == total_captures
    
    def create_screenshot_index(self):
        """Crear un archivo índice con todos los screenshots"""
        index_content = """# 📸 SCREENSHOTS DEL PROYECTO 3D2Y BLOG MVP V3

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

- **Resolución**: 1920x1080
- **Navegador**: Chrome Headless
- **Fecha de captura**: {fecha}
- **Proyecto**: 3D2Y Blog MVP V3

## 🔗 Enlaces Útiles

- **Repositorio**: https://github.com/Paracelso22/3D2Y_BLOG_V3
- **Documentación**: PRESENTACION_PROYECTO.md
- **API Docs**: http://localhost:8000/api/schema/swagger-ui/

---
*Screenshots generados automáticamente para la presentación del proyecto*
""".format(fecha=time.strftime('%Y-%m-%d %H:%M:%S'))
        
        index_path = os.path.join(self.screenshots_dir, "README.md")
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(index_content)
        
        print(f"✅ Archivo índice creado: {index_path}")
    
    def cleanup(self):
        """Limpiar recursos"""
        if self.driver:
            self.driver.quit()
            print("✅ Driver cerrado")

def main():
    """Función principal"""
    print("🚀 Iniciando captura de screenshots del proyecto 3D2Y Blog MVP V3")
    print("=" * 60)
    
    # Verificar dependencias
    try:
        import selenium
        import PIL
        print("✅ Dependencias verificadas")
    except ImportError as e:
        print(f"❌ Dependencia faltante: {e}")
        print("💡 Instala con: pip install selenium pillow")
        return
    
    # Crear capturador
    capturer = ScreenshotCapture()
    
    try:
        # Capturar screenshots
        success = capturer.capture_all_screenshots()
        
        if success:
            # Crear índice
            capturer.create_screenshot_index()
            
            print("\n🎉 ¡Proceso completado exitosamente!")
            print(f"📁 Los screenshots están en: {capturer.screenshots_dir}/")
            print("📄 Revisa el archivo README.md en esa carpeta para ver la galería")
        else:
            print("\n⚠️ Algunos screenshots no se pudieron capturar")
            print("🔍 Verifica que el servidor esté corriendo en http://localhost:8000")
    
    except KeyboardInterrupt:
        print("\n⏹️ Proceso interrumpido por el usuario")
    
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
    
    finally:
        # Limpiar recursos
        capturer.cleanup()

if __name__ == "__main__":
    main()









