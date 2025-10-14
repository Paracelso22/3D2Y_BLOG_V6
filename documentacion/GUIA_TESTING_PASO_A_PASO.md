# 🧪 GUÍA DE TESTING PASO A PASO
## 3D2Y Blog V5 - Diseño Responsive

---

**⚠️ ESTE ARCHIVO NO SE INCLUYE EN EL CONTROL DE VERSIONES**

Esta guía te ayudará a probar cada característica implementada de forma sistemática.

---

## 📋 ÍNDICE

1. [Preparación del Entorno](#1-preparación-del-entorno)
2. [Testing de Funcionalidad Backend](#2-testing-de-funcionalidad-backend)
3. [Testing de Diseño Responsive](#3-testing-de-diseño-responsive)
4. [Testing en Dispositivos Reales](#4-testing-en-dispositivos-reales)
5. [Testing de Funcionalidades JavaScript](#5-testing-de-funcionalidades-javascript)
6. [Checklist Final de QA](#6-checklist-final-de-qa)

---

## 1. PREPARACIÓN DEL ENTORNO

### 1.1 Verificar Instalación

```bash
# 1. Verificar que estés en el directorio correcto
cd 3D2Y_BLOG_V5

# 2. Activar entorno virtual
# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

# 3. Verificar que las dependencias estén instaladas
pip list | findstr Django
# Debe mostrar: Django 5.2.5
```

**✅ Resultado esperado:**
- Prompt debe mostrar `(venv)` al inicio
- Django y demás paquetes deben estar instalados

---

### 1.2 Verificar Base de Datos

```bash
# 1. Aplicar migraciones (si aún no lo has hecho)
python manage.py migrate

# 2. Verificar que la base de datos existe
# Debe existir el archivo db.sqlite3 en la raíz
```

**✅ Resultado esperado:**
```
Operations to perform:
  Apply all migrations: admin, auth, blog_posts, contenttypes, sessions
Running migrations:
  No migrations to apply.
```

---

### 1.3 Crear Datos de Prueba (Opcional)

```bash
# Si tienes el comando de datos de ejemplo
python manage.py crear_datos_ejemplo

# O manualmente crear un superusuario
python manage.py createsuperuser
```

**Datos sugeridos para superusuario:**
- Username: `admin`
- Email: `admin@3d2y.com`
- Password: `admin123` (o uno seguro para producción)

---

## 2. TESTING DE FUNCIONALIDAD BACKEND

### 2.1 Ejecutar Pruebas Unitarias

```bash
# Ejecutar TODAS las pruebas
python manage.py test

# Solo pruebas de blog_posts
python manage.py test apps.blog_posts

# Solo pruebas de API
python manage.py test apps.api

# Con más detalle (verbosity 2)
python manage.py test --verbosity=2
```

**✅ Resultado esperado:**
```
Ran 28 tests in X.XXs

OK (algunas pueden fallar por templates, es normal)
```

**📊 Tests críticos que DEBEN pasar:**
- ✅ CategoriaModelTest (3/3)
- ✅ PostModelTest (5/5)
- ✅ TagModelTest (3/3)
- ✅ ComentarioModelTest (3/3)
- ✅ RecursoModelTest (3/3)
- ✅ Todos los tests de API

---

### 2.2 Iniciar el Servidor

```bash
# Iniciar servidor de desarrollo
python manage.py runserver

# O en un puerto específico
python manage.py runserver 8080
```

**✅ Resultado esperado:**
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

**📝 Nota:** Deja el servidor corriendo para los siguientes tests

---

### 2.3 Probar Acceso a URLs Principales

Abre tu navegador y verifica estas URLs:

| URL | Descripción | Status Esperado |
|-----|-------------|-----------------|
| http://127.0.0.1:8000/ | Página principal | ✅ 200 OK |
| http://127.0.0.1:8000/admin/ | Panel admin | ✅ 200 OK |
| http://127.0.0.1:8000/api/ | API Root | ✅ 200 OK |
| http://127.0.0.1:8000/api/swagger/ | Documentación API | ✅ 200 OK |
| http://127.0.0.1:8000/posts/ | Lista de posts | ✅ 200 OK |

**✅ Checklist:**
- [ ] Todas las URLs cargan sin error 500
- [ ] El admin muestra el login
- [ ] La API muestra el navegador de DRF
- [ ] Swagger muestra la documentación

---

### 2.4 Probar Funcionalidad del Admin

1. **Acceder al admin:**
   ```
   URL: http://127.0.0.1:8000/admin/
   Usuario: admin (el que creaste)
   Contraseña: tu contraseña
   ```

2. **Verificar modelos visibles:**
   - [ ] ✅ Categorías
   - [ ] ✅ Posts
   - [ ] ✅ Tags
   - [ ] ✅ Comentarios
   - [ ] ✅ Recursos

3. **Crear un post de prueba:**
   - Clic en "Posts" → "Agregar Post"
   - Llenar campos:
     - Título: "Post de Prueba Responsive"
     - Contenido: "Este es un post para probar el diseño responsive"
     - Estado: "Publicado"
   - Guardar

**✅ Resultado esperado:**
- El post se crea exitosamente
- Aparece en la lista de posts

---

### 2.5 Probar la API

#### Método 1: Navegador (más fácil)

1. **Ir a:** http://127.0.0.1:8000/api/posts/
2. **Verificar respuesta JSON** con lista de posts

#### Método 2: Swagger UI (recomendado)

1. **Ir a:** http://127.0.0.1:8000/api/swagger/
2. **Expandir:** `GET /api/posts/`
3. **Clic en:** "Try it out"
4. **Clic en:** "Execute"

**✅ Resultado esperado:**
```json
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "titulo": "Post de Prueba Responsive",
      "resumen": "...",
      "estado": "publicado"
    }
  ]
}
```

---

## 3. TESTING DE DISEÑO RESPONSIVE

### 3.1 Abrir Chrome DevTools

1. **Abrir tu sitio:** http://127.0.0.1:8000/
2. **Presionar:** `F12` o `Ctrl + Shift + I`
3. **Activar modo dispositivo:** Clic en el ícono de teléfono/tablet (Toggle Device Toolbar)
   - Atajo: `Ctrl + Shift + M`

---

### 3.2 Probar en Diferentes Resoluciones

#### Test 1: iPhone SE (375px x 667px)

**Pasos:**
1. Seleccionar "iPhone SE" del menú
2. Recargar página: `Ctrl + R`

**✅ Verificar:**
- [ ] El header se ajusta correctamente (2 filas)
- [ ] El logo es más pequeño (40px x 40px)
- [ ] Aparece el botón "☰ Menú"
- [ ] El sidebar está debajo del contenido principal
- [ ] Los posts se muestran en 1 columna
- [ ] Las imágenes no se salen del contenedor
- [ ] El texto es legible (tamaño ≥ 16px)
- [ ] Los botones son fáciles de presionar

**📸 Captura de pantalla:** Guardar para el informe

---

#### Test 2: iPhone 12 Pro (390px x 844px)

**Pasos:**
1. Seleccionar "iPhone 12 Pro"
2. Recargar página

**✅ Verificar:**
- [ ] Similar a iPhone SE
- [ ] Menú hamburguesa visible
- [ ] Contenido se adapta correctamente

---

#### Test 3: iPad (768px x 1024px)

**Pasos:**
1. Seleccionar "iPad"
2. Recargar página

**✅ Verificar:**
- [ ] Header en una sola fila
- [ ] Sidebar visible al lado del contenido (layout de 2 columnas)
- [ ] Posts en 2-3 columnas (grid)
- [ ] Mayor aprovechamiento del espacio

---

#### Test 4: Desktop (1920px x 1080px)

**Pasos:**
1. Seleccionar "Responsive"
2. Ajustar ancho a 1920px

**✅ Verificar:**
- [ ] Layout completo visible
- [ ] Sidebar permanente
- [ ] Posts en 3+ columnas
- [ ] Todos los botones del header visibles
- [ ] No hay menú hamburguesa (solo ☰ Menú sin funcionalidad)

---

### 3.3 Probar Breakpoints Específicos

Usa la barra de resolución personalizada:

| Ancho | Esperado |
|-------|----------|
| 320px | Móvil muy pequeño - Layout mínimo |
| 480px | Móvil estándar - Breakpoint aplicado |
| 768px | Tablet - Cambio de layout |
| 1024px | Desktop pequeño - Layout completo |
| 1440px | Desktop - Espaciado amplio |

**✅ En cada breakpoint verificar:**
- [ ] No hay scroll horizontal
- [ ] Elementos no se solapan
- [ ] Texto legible
- [ ] Imágenes proporcionales

---

## 4. TESTING EN DISPOSITIVOS REALES

### 4.1 Preparar Servidor para Red Local

```bash
# 1. Detener el servidor actual (Ctrl + C)

# 2. Encontrar tu IP local
# Windows:
ipconfig
# Buscar "Dirección IPv4" en tu adaptador WiFi
# Ejemplo: 192.168.1.10

# Linux/Mac:
ifconfig
# Buscar "inet" en tu interfaz activa

# 3. Iniciar servidor en red
python manage.py runserver 0.0.0.0:8000
```

**✅ Resultado esperado:**
```
Starting development server at http://0.0.0.0:8000/
```

---

### 4.2 Conectar desde tu Smartphone

**Requisitos:**
- Tu computadora y smartphone en la MISMA red WiFi

**Pasos:**
1. En tu smartphone, abrir navegador (Chrome, Safari, etc.)
2. Ir a: `http://TU_IP:8000`
   - Ejemplo: `http://192.168.1.10:8000`

**✅ Verificar en móvil real:**
- [ ] La página carga correctamente
- [ ] Menú hamburguesa funciona al tocarlo
- [ ] Scroll suave
- [ ] Zoom no se activa al tocar inputs
- [ ] Botones fáciles de presionar
- [ ] Enlaces funcionan correctamente
- [ ] Imágenes cargan bien

**📸 Tomar fotos:** Para documentación del informe

---

### 4.3 Probar en Tablet (si disponible)

Repetir el proceso en tablet:
- [ ] Layout de 2 columnas visible
- [ ] Sidebar al costado
- [ ] Mayor espacio aprovechado

---

## 5. TESTING DE FUNCIONALIDADES JAVASCRIPT

### 5.1 Menú Hamburguesa

**Test en móvil (< 768px):**

1. **Abrir DevTools** en modo iPhone SE
2. **Estado inicial:**
   - [ ] Botón muestra "☰ Menú"
   - [ ] Menú de navegación NO visible

3. **Hacer clic en "☰ Menú":**
   - [ ] Botón cambia a "✕ Cerrar"
   - [ ] Menú se despliega
   - [ ] Enlaces visibles
   - [ ] Dropdowns funcionan

4. **Hacer clic en un enlace:**
   - [ ] Navega a la página
   - [ ] Menú se cierra automáticamente

5. **Abrir menú y redimensionar a desktop (> 768px):**
   - [ ] Menú se cierra automáticamente
   - [ ] Sidebar vuelve a ser visible

---

### 5.2 Modo Oscuro / Nocturno

1. **Hacer clic en botón "Modo oscuro":**
   - [ ] Fondo cambia a oscuro
   - [ ] Texto cambia a claro
   - [ ] Botón cambia a "☀️ Modo Día"

2. **Recargar la página:**
   - [ ] Preferencia se mantiene (localStorage)
   - [ ] Sigue en modo oscuro

3. **Cambiar a modo día:**
   - [ ] Vuelve a colores originales
   - [ ] Preferencia se guarda

---

### 5.3 Interactividad de Dropdowns

**En sidebar:**

1. **Desktop (> 768px):**
   - [ ] Hover sobre "Categorías ▼" muestra submenu
   - [ ] Click también funciona

2. **Móvil (< 768px):**
   - [ ] Click en "Categorías ▼" despliega opciones
   - [ ] Click nuevamente las oculta

---

### 5.4 Smooth Scroll (Enlaces internos)

Si hay enlaces con `#`:

1. **Click en enlace interno** (ej: `<a href="#novedades">`)
2. **Verificar:**
   - [ ] Scroll suave hacia la sección
   - [ ] No salto brusco

---

## 6. CHECKLIST FINAL DE QA

### 6.1 Funcionalidad General

**Backend:**
- [ ] Todas las URLs principales cargan (/, /admin/, /api/)
- [ ] Admin funciona correctamente
- [ ] API responde con JSON válido
- [ ] Swagger UI muestra documentación
- [ ] Base de datos se actualiza correctamente

**Frontend:**
- [ ] Todos los templates renderizan
- [ ] CSS se carga correctamente
- [ ] JavaScript funciona sin errores de consola
- [ ] Imágenes cargan correctamente

---

### 6.2 Responsive Design

**Móvil (320px - 767px):**
- [ ] Layout de 1 columna
- [ ] Menú hamburguesa funcional
- [ ] Sidebar oculto por defecto
- [ ] Header en 2 filas
- [ ] Imágenes adaptadas
- [ ] Texto legible (≥ 16px)
- [ ] Botones táctiles (≥ 44px)
- [ ] No hay scroll horizontal

**Tablet (768px - 1023px):**
- [ ] Layout de 2 columnas
- [ ] Sidebar visible
- [ ] Grid de posts adaptado
- [ ] Header en 1 fila
- [ ] Buen uso del espacio

**Desktop (≥ 1024px):**
- [ ] Layout completo
- [ ] Todos los elementos visibles
- [ ] Grid de 3+ columnas
- [ ] Sin menú hamburguesa activo

---

### 6.3 Compatibilidad de Navegadores

**Probar en:**
- [ ] Chrome (última versión)
- [ ] Firefox (última versión)
- [ ] Edge (última versión)
- [ ] Safari (si tienes Mac/iOS)

**En cada navegador verificar:**
- [ ] Layout correcto
- [ ] CSS se aplica bien
- [ ] JavaScript funciona
- [ ] No hay errores en consola

---

### 6.4 Performance

**Verificar tiempos de carga:**

1. **Abrir DevTools** → Pestaña "Network"
2. **Recargar página** (Ctrl + Shift + R)
3. **Verificar:**
   - [ ] Tiempo total < 3 segundos
   - [ ] DOMContentLoaded < 1 segundo
   - [ ] Load < 2 segundos

**En conexión lenta (3G):**

1. **DevTools** → Network → Throttling → "Slow 3G"
2. **Recargar página**
3. **Verificar:**
   - [ ] Contenido crítico carga primero
   - [ ] Experiencia aceptable

---

### 6.5 Accesibilidad Básica

**Navegación con teclado:**
- [ ] Tab navega entre elementos
- [ ] Enter activa botones/enlaces
- [ ] Escape cierra menú móvil

**Contraste:**
- [ ] Texto legible sobre fondos
- [ ] Botones distinguibles
- [ ] Enlaces identificables

---

### 6.6 Pruebas Específicas de V5

**Características nuevas de V5:**
- [ ] Media queries funcionan en todos los breakpoints
- [ ] Menú hamburguesa aparece/desaparece según tamaño
- [ ] Meta tags presentes en HTML (View Source)
- [ ] Modo oscuro persiste con localStorage
- [ ] Imágenes responsive (no se distorsionan)
- [ ] Formularios usables en móvil (font-size 16px)

---

## 7. DOCUMENTAR RESULTADOS

### 7.1 Capturas de Pantalla Requeridas

**Para el informe, capturar:**

1. **Desktop - Home completo (1920px)**
2. **Tablet - Home (768px)**
3. **Móvil - Home con menú cerrado (375px)**
4. **Móvil - Home con menú abierto (375px)**
5. **Móvil - Detalle de post (375px)**
6. **Chrome DevTools - Modo responsive activo**
7. **Chrome DevTools - Consola sin errores**
8. **Swagger UI - Documentación API**
9. **Admin - Panel de posts**
10. **Testing - Resultado de pruebas unitarias**

**Guardar en:** `documentacion/screenshots/`

---

### 7.2 Crear Reporte de Bugs (si los hay)

Si encuentras problemas, documentar:

```markdown
## BUG #1: [Título del bug]

**Severidad:** Alta / Media / Baja

**Descripción:**
[Descripción detallada]

**Pasos para reproducir:**
1. Ir a URL X
2. Hacer click en Y
3. Ver error Z

**Comportamiento esperado:**
[Qué debería pasar]

**Comportamiento actual:**
[Qué pasa realmente]

**Navegador:** Chrome 119
**Dispositivo:** iPhone SE (375px)
**Screenshot:** [adjuntar]

**Solución propuesta:**
[Si la conoces]
```

---

## 8. TESTS AUTOMATIZADOS (OPCIONAL)

### 8.1 Ejecutar Tests con Coverage

```bash
# Instalar coverage (si no lo tienes)
pip install coverage

# Ejecutar tests con coverage
coverage run --source='.' manage.py test

# Ver reporte
coverage report

# Generar HTML
coverage html
# Abrir: htmlcov/index.html
```

**✅ Meta de coverage:**
- Mínimo 70%
- Ideal 85%+

---

### 8.2 Tests de Integración Manual

**Flujo completo de usuario:**

1. **Como visitante:**
   - [ ] Entrar al home
   - [ ] Ver lista de posts
   - [ ] Abrir un post
   - [ ] Ver comentarios
   - [ ] Buscar un post

2. **Como admin:**
   - [ ] Login en /admin/
   - [ ] Crear nuevo post
   - [ ] Editar post
   - [ ] Aprobar comentario
   - [ ] Logout

3. **Vía API:**
   - [ ] GET /api/posts/
   - [ ] GET /api/posts/1/
   - [ ] POST /api/posts/1/like/
   - [ ] POST /api/posts/1/comentar/

---

## 9. VALIDACIÓN FINAL

### 9.1 Checklist Pre-Entrega

**Código:**
- [ ] Sin errores en consola del navegador
- [ ] Sin errores 500 en servidor
- [ ] Todas las pruebas unitarias críticas pasan
- [ ] Sin warnings importantes

**Documentación:**
- [ ] README.md actualizado
- [ ] GUIA_INFORME_PRESENTACION.md completa
- [ ] Screenshots capturadas
- [ ] Comentarios en código clave

**Git:**
- [ ] Commits realizados
- [ ] .gitignore configurado
- [ ] Repositorio limpio (sin archivos innecesarios)

**Responsive:**
- [ ] Funciona en móviles (< 768px)
- [ ] Funciona en tablets (768px - 1023px)
- [ ] Funciona en desktop (≥ 1024px)
- [ ] Probado en dispositivo real

---

### 9.2 Demo Práctica

**Preparar demo de 5 minutos:**

1. **Mostrar en desktop** (30 seg)
   - Home completo
   - Navegación

2. **Abrir DevTools y cambiar a móvil** (30 seg)
   - Mostrar adaptación automática

3. **Demostrar menú hamburguesa** (30 seg)
   - Abrir/cerrar
   - Navegar

4. **Cambiar entre dispositivos** (1 min)
   - iPhone → iPad → Desktop
   - Mostrar breakpoints

5. **Mostrar en dispositivo real** (1 min)
   - Abrir en tu teléfono
   - Interactuar

6. **Mostrar API/Admin** (1 min)
   - Swagger UI
   - Panel admin

7. **Mostrar tests** (30 seg)
   - Ejecutar `python manage.py test`

---

## 10. TIPS DE DEBUGGING

### 10.1 Si algo no funciona...

**CSS no se aplica:**
```bash
# Hard refresh del navegador
Ctrl + Shift + R (Windows)
Cmd + Shift + R (Mac)

# Verificar que el archivo se carga
# DevTools → Network → Buscar "global.css"
```

**JavaScript no funciona:**
```bash
# Abrir consola (F12 → Console)
# Ver errores en rojo
# Verificar que script.js se carga
```

**Menú hamburguesa no aparece:**
```bash
# Verificar en DevTools:
# 1. ¿Ancho < 768px?
# 2. ¿CSS .sidebar__menu-button existe?
# 3. ¿JavaScript cargado sin errores?
```

**Template no carga:**
```bash
# Ver terminal del servidor
# Buscar error TemplateDoesNotExist
# Verificar ruta del template
```

---

### 10.2 Comandos Útiles de Debugging

```bash
# Ver SQL queries en terminal
python manage.py runserver --settings=settings.development

# Modo debug de Django shell
python manage.py shell
>>> from apps.blog_posts.models import Post
>>> Post.objects.all()

# Limpiar cache del navegador
# Chrome: Ctrl + Shift + Delete → Clear browsing data

# Resetear base de datos
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

---

## 📊 TABLA DE ESTADO DE TESTING

| Categoría | Tests | Pasados | Fallidos | %
 |
|-----------|-------|---------|----------|-------|
| Modelos | 17 | ✅ | ❌ | % |
| Vistas | 11 | ✅ | ❌ | % |
| API | 20+ | ✅ | ❌ | % |
| Responsive | Manual | ✅ | ❌ | % |
| JavaScript | Manual | ✅ | ❌ | % |
| **TOTAL** | **48+** | **XX** | **XX** | **XX%** |

**Actualizar después de cada sesión de testing**

---

## ✅ CONCLUSIÓN

Esta guía te ayuda a:
- ✅ Verificar que todo funcione correctamente
- ✅ Probar el diseño responsive sistemáticamente
- ✅ Documentar resultados para el informe
- ✅ Detectar bugs antes de la entrega

**Recuerda:**
- Probar en MÚLTIPLES dispositivos
- Documentar con CAPTURAS
- Anotar PROBLEMAS encontrados
- SOLUCIONAR antes de entregar

---

**📱 ¡Buena suerte con el testing!**

*Última actualización: Octubre 2025*  
*Proyecto: 3D2Y Blog V5*


