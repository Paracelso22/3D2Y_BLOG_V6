# DOCUMENTACIÓN DE MÓDULOS DEL SISTEMA
## 3D2Y BLOG V4

---

## ÍNDICE

1. [Módulo Blog Posts](#módulo-blog-posts)
2. [Módulo API REST](#módulo-api-rest)
3. [Módulo de Autenticación](#módulo-de-autenticación)
4. [Módulo de Archivos Estáticos](#módulo-de-archivos-estáticos)
5. [Matriz de Entrada/Salida](#matriz-de-entradasalida)

---

## MÓDULO BLOG POSTS

### Descripción General
Módulo principal del sistema que gestiona todas las funcionalidades relacionadas con las publicaciones del blog, incluyendo categorías, tags, comentarios y recursos.

### Ubicación
`apps/blog_posts/`

### Componentes

#### 1. Modelos de Datos

##### Modelo: Post
**Descripción:** Representa una publicación del blog

**Campos:**
- `titulo` (CharField): Título del post, máximo 200 caracteres
- `slug` (SlugField): URL amigable, generada automáticamente
- `contenido` (TextField): Contenido completo del post
- `resumen` (TextField): Resumen breve del post
- `imagen_principal` (ImageField): Imagen destacada, opcional
- `categoria` (ForeignKey): Relación con Categoría
- `tags` (ManyToManyField): Etiquetas del post
- `fecha_creacion` (DateTimeField): Fecha de creación automática
- `fecha_publicacion` (DateTimeField): Fecha de publicación
- `fecha_actualizacion` (DateTimeField): Última actualización automática
- `estado` (CharField): borrador/publicado/archivado
- `likes` (PositiveIntegerField): Contador de likes
- `vistas` (PositiveIntegerField): Contador de vistas

**Métodos:**
- `save()`: Genera slug automáticamente si no existe
- `__str__()`: Retorna el título del post

**Datos de Entrada:**
```python
{
    "titulo": "String (requerido)",
    "contenido": "String (requerido)",
    "resumen": "String (requerido)",
    "categoria_id": "Integer (requerido)",
    "estado": "String (opciones: borrador/publicado/archivado)",
    "imagen_principal": "File (opcional)"
}
```

**Datos de Salida:**
```python
{
    "id": 1,
    "titulo": "Mi Primer Post",
    "slug": "mi-primer-post",
    "contenido": "Contenido completo...",
    "resumen": "Resumen del post...",
    "categoria": {
        "id": 1,
        "nombre": "Tutoriales"
    },
    "tags": [
        {"id": 1, "nombre": "3D"},
        {"id": 2, "nombre": "Tutorial"}
    ],
    "fecha_creacion": "2025-10-10T10:00:00Z",
    "fecha_publicacion": "2025-10-10T10:00:00Z",
    "estado": "publicado",
    "likes": 15,
    "vistas": 120,
    "imagen_principal": "/media/posts/imagen.jpg"
}
```

##### Modelo: Categoría
**Descripción:** Categoriza los posts del blog

**Campos:**
- `nombre` (CharField): Nombre de la categoría, máximo 100 caracteres
- `descripcion` (TextField): Descripción de la categoría
- `color` (CharField): Código hexadecimal del color

**Datos de Entrada:**
```python
{
    "nombre": "String (requerido)",
    "descripcion": "String (opcional)",
    "color": "String (formato #RRGGBB)"
}
```

**Datos de Salida:**
```python
{
    "id": 1,
    "nombre": "Tutoriales",
    "descripcion": "Guías y tutoriales paso a paso",
    "color": "#003366"
}
```

##### Modelo: Tag
**Descripción:** Etiquetas para clasificar posts

**Campos:**
- `nombre` (CharField): Nombre del tag, máximo 50 caracteres

**Datos de Entrada:**
```python
{
    "nombre": "String (requerido)"
}
```

**Datos de Salida:**
```python
{
    "id": 1,
    "nombre": "3D"
}
```

##### Modelo: Comentario
**Descripción:** Comentarios de usuarios en los posts

**Campos:**
- `post` (ForeignKey): Post al que pertenece
- `nombre` (CharField): Nombre del comentarista
- `email` (EmailField): Email del comentarista
- `contenido` (TextField): Contenido del comentario
- `fecha_creacion` (DateTimeField): Fecha automática
- `aprobado` (BooleanField): Estado de aprobación

**Datos de Entrada:**
```python
{
    "post_id": "Integer (requerido)",
    "nombre": "String (requerido)",
    "email": "String email válido (requerido)",
    "contenido": "String (requerido, mínimo 10 caracteres)"
}
```

**Datos de Salida:**
```python
{
    "id": 1,
    "post_id": 5,
    "nombre": "Juan Pérez",
    "email": "juan@example.com",
    "contenido": "Excelente artículo!",
    "fecha_creacion": "2025-10-10T11:00:00Z",
    "aprobado": false
}
```

##### Modelo: Recurso
**Descripción:** Recursos adicionales adjuntos a posts

**Campos:**
- `post` (ForeignKey): Post al que pertenece
- `tipo` (CharField): link/pdf/imagen/video
- `titulo` (CharField): Título del recurso
- `url` (URLField): URL del recurso
- `archivo` (FileField): Archivo subido, opcional
- `descripcion` (TextField): Descripción del recurso

**Datos de Entrada:**
```python
{
    "post_id": "Integer (requerido)",
    "tipo": "String (opciones: link/pdf/imagen/video)",
    "titulo": "String (requerido)",
    "url": "String URL válida (opcional)",
    "archivo": "File (opcional)",
    "descripcion": "String (opcional)"
}
```

**Datos de Salida:**
```python
{
    "id": 1,
    "post_id": 5,
    "tipo": "link",
    "titulo": "Documentación oficial",
    "url": "https://example.com/docs",
    "descripcion": "Enlace a la documentación completa"
}
```

#### 2. Vistas (Views)

##### Vista: home
**Ruta:** `/`
**Método:** GET
**Descripción:** Página principal del blog

**Datos de Entrada:**
- Ninguno

**Datos de Salida:**
```python
{
    "posts_recientes": [Post, Post, Post],  # Últimos 3 posts
    "categorias": [Categoria, Categoria]     # Todas las categorías
}
```

##### Vista: blog_list
**Ruta:** `/blog/`
**Método:** GET
**Descripción:** Lista todos los posts publicados con paginación

**Datos de Entrada:**
```python
{
    "page": "Integer (opcional, default=1)"
}
```

**Datos de Salida:**
```python
{
    "posts": "Page object con lista de posts",
    "categorias": [Categoria, Categoria],
    "total_posts": 25
}
```

##### Vista: blog_detail
**Ruta:** `/blog/<slug>/`
**Método:** GET, POST
**Descripción:** Detalle de un post específico

**Datos de Entrada (GET):**
```python
{
    "slug": "String (parámetro de URL)"
}
```

**Datos de Entrada (POST - agregar comentario):**
```python
{
    "nombre": "String (requerido)",
    "email": "String (requerido)",
    "contenido": "String (requerido)"
}
```

**Datos de Salida:**
```python
{
    "post": Post object,
    "comentarios": [Comentario aprobado, Comentario aprobado],
    "recursos": [Recurso, Recurso],
    "posts_relacionados": [Post, Post, Post]
}
```

##### Vista: posts_por_categoria
**Ruta:** `/blog/categoria/<categoria_id>/`
**Método:** GET
**Descripción:** Filtra posts por categoría

**Datos de Entrada:**
```python
{
    "categoria_id": "Integer (parámetro de URL)",
    "page": "Integer (opcional)"
}
```

**Datos de Salida:**
```python
{
    "categoria": Categoria object,
    "posts": "Page object con posts filtrados",
    "categorias": [Categoria, Categoria]
}
```

##### Vista: search_results
**Ruta:** `/search/`
**Método:** GET
**Descripción:** Búsqueda de posts

**Datos de Entrada:**
```python
{
    "q": "String (término de búsqueda)"
}
```

**Datos de Salida:**
```python
{
    "posts": [Post, Post],
    "query": "término buscado",
    "total_resultados": 15
}
```

##### Vista: admin_dashboard
**Ruta:** `/admin-dashboard/`
**Método:** GET
**Descripción:** Panel administrativo (requiere autenticación)

**Datos de Entrada:**
- Ninguno (requiere usuario autenticado)

**Datos de Salida:**
```python
{
    "total_posts": 50,
    "posts_publicados": 35,
    "posts_borrador": 15,
    "total_categorias": 8,
    "posts_recientes": [Post, Post, Post]
}
```

##### Vista: quick_post_create
**Ruta:** `/admin-dashboard/quick-post/`
**Método:** GET, POST
**Descripción:** Crear post rápidamente (requiere autenticación)

**Datos de Entrada (POST):**
```python
{
    "titulo": "String (requerido)",
    "contenido": "String (requerido)",
    "categoria_id": "Integer (opcional)"
}
```

**Datos de Salida:**
- Redirección a admin_dashboard
- Mensaje de éxito/error

#### 3. URLs del Módulo

| Ruta | Nombre | Vista | Método |
|------|--------|-------|--------|
| `/` | home | home | GET |
| `/blog/` | blog_list | blog_list | GET |
| `/blog/<slug>/` | blog_detail | blog_detail | GET, POST |
| `/blog/categoria/<int:pk>/` | posts_por_categoria | posts_por_categoria | GET |
| `/search/` | search_results | search_results | GET |
| `/admin-dashboard/` | admin_dashboard | admin_dashboard | GET |
| `/admin-dashboard/quick-post/` | quick_post_create | quick_post_create | GET, POST |
| `/admin-dashboard/manage-posts/` | manage_posts | manage_posts | GET, POST |

---

## MÓDULO API REST

### Descripción General
Módulo que proporciona una API REST completa para acceder programáticamente a todas las funcionalidades del blog.

### Ubicación
`apps/api/`

### Tecnologías Utilizadas
- Django REST Framework 3.15.2
- drf-spectacular (Documentación OpenAPI)
- django-filter (Filtrado avanzado)
- django-cors-headers (CORS)

### Componentes

#### 1. Serializers

##### PostSerializer
**Descripción:** Serializa objetos Post para la API

**Campos Incluidos:**
```python
[
    'id', 'titulo', 'slug', 'contenido', 'resumen',
    'categoria', 'tags', 'imagen_principal',
    'fecha_creacion', 'fecha_publicacion', 'fecha_actualizacion',
    'estado', 'likes', 'vistas', 'comentarios_count'
]
```

**Campos de Solo Lectura:**
- `id`, `slug`, `fecha_creacion`, `fecha_actualizacion`, `likes`, `vistas`, `comentarios_count`

**Relaciones:**
- `categoria`: Nested serialization (CategoriaSerializer)
- `tags`: Nested serialization (TagSerializer)

##### CategoriaSerializer
**Descripción:** Serializa objetos Categoría

**Campos:** `['id', 'nombre', 'descripcion', 'color']`

##### TagSerializer
**Descripción:** Serializa objetos Tag

**Campos:** `['id', 'nombre']`

##### ComentarioSerializer
**Descripción:** Serializa objetos Comentario

**Campos:** `['id', 'post', 'nombre', 'email', 'contenido', 'fecha_creacion', 'aprobado']`

##### RecursoSerializer
**Descripción:** Serializa objetos Recurso

**Campos:** `['id', 'post', 'tipo', 'titulo', 'url', 'archivo', 'descripcion']`

#### 2. ViewSets

##### PostViewSet
**Descripción:** CRUD completo para posts

**Endpoints:**

**Listar Posts**
```
GET /api/posts/
```
**Parámetros de Query:**
- `search`: Búsqueda en título, contenido, resumen
- `categoria`: Filtrar por ID de categoría
- `estado`: Filtrar por estado (borrador/publicado/archivado)
- `ordering`: Ordenar (-fecha_publicacion, titulo, -likes, -vistas)
- `page`: Número de página

**Respuesta:**
```json
{
    "count": 25,
    "next": "http://localhost:8000/api/posts/?page=2",
    "previous": null,
    "results": [
        {
            "id": 1,
            "titulo": "Post de ejemplo",
            "slug": "post-de-ejemplo",
            "resumen": "Resumen...",
            "categoria": {"id": 1, "nombre": "Tutoriales"},
            "estado": "publicado",
            "likes": 10,
            "vistas": 50
        }
    ]
}
```

**Obtener Post**
```
GET /api/posts/{id}/
```
**Respuesta:** Objeto Post completo con comentarios y recursos

**Crear Post (Requiere autenticación)**
```
POST /api/posts/
```
**Entrada:**
```json
{
    "titulo": "Nuevo Post",
    "contenido": "Contenido del post...",
    "resumen": "Resumen...",
    "categoria_id": 1,
    "estado": "borrador"
}
```

**Actualizar Post (Requiere autenticación)**
```
PUT/PATCH /api/posts/{id}/
```

**Eliminar Post (Requiere autenticación)**
```
DELETE /api/posts/{id}/
```

**Acciones Personalizadas:**

**Dar Like**
```
POST /api/posts/{id}/like/
```
**Respuesta:**
```json
{
    "message": "Like agregado",
    "likes": 11
}
```

**Comentar**
```
POST /api/posts/{id}/comentar/
```
**Entrada:**
```json
{
    "nombre": "Juan Pérez",
    "email": "juan@example.com",
    "contenido": "Excelente artículo!"
}
```

**Posts Populares**
```
GET /api/posts/populares/
```
**Respuesta:** Lista de posts ordenados por likes

**Posts Recientes**
```
GET /api/posts/recientes/
```
**Respuesta:** Últimos 10 posts publicados

**Estadísticas**
```
GET /api/posts/estadisticas/
```
**Respuesta:**
```json
{
    "total_posts": 50,
    "posts_publicados": 35,
    "posts_borrador": 15,
    "total_likes": 500,
    "total_vistas": 2500,
    "promedio_likes": 10.0
}
```

##### CategoriaViewSet
**Descripción:** CRUD completo para categorías

**Endpoints:**
```
GET    /api/categorias/          - Listar
GET    /api/categorias/{id}/     - Obtener
POST   /api/categorias/          - Crear
PUT    /api/categorias/{id}/     - Actualizar
DELETE /api/categorias/{id}/     - Eliminar
GET    /api/categorias/{id}/posts/ - Posts de la categoría
GET    /api/categorias/estadisticas/ - Estadísticas
```

##### TagViewSet
**Descripción:** CRUD completo para tags

**Endpoints:**
```
GET    /api/tags/              - Listar
GET    /api/tags/{id}/         - Obtener
POST   /api/tags/              - Crear
PUT    /api/tags/{id}/         - Actualizar
DELETE /api/tags/{id}/         - Eliminar
GET    /api/tags/{id}/posts/   - Posts con este tag
```

##### ComentarioViewSet
**Descripción:** Gestión de comentarios

**Endpoints:**
```
GET    /api/comentarios/           - Listar
GET    /api/comentarios/{id}/      - Obtener
POST   /api/comentarios/           - Crear
PUT    /api/comentarios/{id}/      - Actualizar
DELETE /api/comentarios/{id}/      - Eliminar
POST   /api/comentarios/{id}/aprobar/ - Aprobar comentario
```

##### RecursoViewSet
**Descripción:** Gestión de recursos

**Endpoints:**
```
GET    /api/recursos/          - Listar
GET    /api/recursos/{id}/     - Obtener
POST   /api/recursos/          - Crear
PUT    /api/recursos/{id}/     - Actualizar
DELETE /api/recursos/{id}/     - Eliminar
```

#### 3. Permisos

**IsStaffOrReadOnly**
- Lectura: Público
- Escritura: Solo usuarios staff

**IsAuthenticatedOrReadOnly**
- Lectura: Público
- Escritura: Usuarios autenticados

#### 4. Documentación Automática

**Swagger UI**
```
GET /api/swagger/
```
Interfaz interactiva para probar la API

**ReDoc**
```
GET /api/redoc/
```
Documentación en formato ReDoc

**Schema OpenAPI**
```
GET /api/schema/
```
Esquema OpenAPI en formato JSON/YAML

---

## MÓDULO DE AUTENTICACIÓN

### Descripción General
Módulo que gestiona la autenticación y autorización de usuarios usando el sistema de Django.

### Componentes

#### Sistema de Usuarios Django
**Modelo:** `django.contrib.auth.models.User`

**Campos principales:**
- `username`: Nombre de usuario único
- `email`: Correo electrónico
- `password`: Contraseña hasheada
- `is_staff`: Acceso al admin
- `is_superuser`: Permisos completos
- `is_active`: Usuario activo

#### Autenticación en Vistas

**Login**
**Ruta:** `/login/`
**Método:** GET, POST

**Entrada:**
```python
{
    "username": "String",
    "password": "String"
}
```

**Salida:**
- Redirección a página principal
- Sesión de usuario creada

**Logout**
**Ruta:** `/logout/`
**Método:** POST

**Salida:**
- Sesión cerrada
- Redirección

#### Autenticación en API

**Métodos soportados:**
1. Session Authentication (cookies)
2. Basic Authentication (username:password en base64)

**Header de autenticación:**
```
Authorization: Basic <base64(username:password)>
```

---

## MÓDULO DE ARCHIVOS ESTÁTICOS

### Descripción General
Gestión de archivos CSS, JavaScript, imágenes y archivos subidos por usuarios.

### Estructura

#### Archivos Estáticos (static/)
```
static/
├── css/
│   └── global.css          - Estilos globales
├── js/
│   └── script.js           - JavaScript general
└── images/
    └── *.jpg/png           - Imágenes del sitio
```

#### Archivos de Media (media/)
```
media/
├── posts/                  - Imágenes de posts
├── recursos/               - Archivos de recursos
└── uploads/                - Otros archivos
```

### Configuración

**Settings (development):**
```python
STATIC_URL = '/static/'
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

**Settings (production):**
```python
STATIC_ROOT = BASE_DIR / 'staticfiles'
# Usar WhiteNoise o CDN
```

---

## MATRIZ DE ENTRADA/SALIDA

### Tabla Completa de Operaciones

| Módulo/Componente | Operación | Entrada | Formato | Salida | Formato |
|-------------------|-----------|---------|---------|--------|---------|
| **Blog Posts - Post** | Crear | titulo, contenido, resumen, categoria_id | Form/JSON | Post object, ID | JSON/HTML |
| **Blog Posts - Post** | Listar | page (opcional) | Query Param | Lista de posts | JSON/HTML |
| **Blog Posts - Post** | Obtener | slug | URL Param | Post completo | JSON/HTML |
| **Blog Posts - Post** | Actualizar | id, campos a actualizar | Form/JSON | Post actualizado | JSON/HTML |
| **Blog Posts - Post** | Eliminar | id | URL Param | Success/Error | JSON/HTML |
| **Blog Posts - Comentario** | Crear | post_id, nombre, email, contenido | Form/JSON | Comentario pendiente | JSON/HTML |
| **Blog Posts - Comentario** | Aprobar | id | URL Param | Comentario aprobado | JSON/HTML |
| **Blog Posts - Búsqueda** | Buscar | q (término) | Query Param | Lista de posts | JSON/HTML |
| **API - Posts** | GET Lista | search, categoria, estado, ordering, page | Query Params | JSON paginado | JSON |
| **API - Posts** | GET Detalle | id | URL Param | Post completo | JSON |
| **API - Posts** | POST Crear | titulo, contenido, resumen, categoria_id | JSON | Post creado | JSON |
| **API - Posts** | PUT Actualizar | id, campos | JSON | Post actualizado | JSON |
| **API - Posts** | DELETE Eliminar | id | URL Param | 204 No Content | - |
| **API - Posts** | POST Like | id | URL Param | message, likes | JSON |
| **API - Posts** | POST Comentar | id, nombre, email, contenido | JSON | Comentario | JSON |
| **API - Posts** | GET Populares | - | - | Lista posts | JSON |
| **API - Posts** | GET Estadísticas | - | - | Objeto stats | JSON |
| **API - Categorías** | GET Lista | search, ordering | Query Params | JSON paginado | JSON |
| **API - Categorías** | POST Crear | nombre, descripcion, color | JSON | Categoría | JSON |
| **API - Categorías** | GET Posts | id | URL Param | Lista posts | JSON |
| **API - Tags** | GET Lista | ordering | Query Param | JSON paginado | JSON |
| **API - Tags** | POST Crear | nombre | JSON | Tag | JSON |
| **API - Comentarios** | GET Lista | post, aprobado | Query Params | JSON paginado | JSON |
| **API - Comentarios** | POST Aprobar | id | URL Param | Comentario | JSON |
| **API - Recursos** | GET Lista | post, tipo | Query Params | JSON paginado | JSON |
| **API - Recursos** | POST Crear | post, tipo, titulo, url | JSON | Recurso | JSON |
| **Autenticación** | Login | username, password | Form | Sesión/Token | Cookie/JSON |
| **Autenticación** | Logout | - | - | Success | Redirect |
| **Dashboard** | Ver | - | - | Estadísticas | HTML |
| **Dashboard** | Crear Post | titulo, contenido, categoria | Form | Post | Redirect |

### Códigos de Estado HTTP

| Código | Descripción | Uso |
|--------|-------------|-----|
| 200 | OK | Operación exitosa (GET, PUT) |
| 201 | Created | Recurso creado (POST) |
| 204 | No Content | Eliminación exitosa (DELETE) |
| 400 | Bad Request | Datos inválidos |
| 401 | Unauthorized | No autenticado |
| 403 | Forbidden | Sin permisos |
| 404 | Not Found | Recurso no encontrado |
| 500 | Server Error | Error interno |

---

## DEPENDENCIAS ENTRE MÓDULOS

```
Blog Posts (Core)
    ├── Depende de: Autenticación (para admin)
    └── Usado por: API REST

API REST
    ├── Depende de: Blog Posts (modelos)
    └── Depende de: Autenticación (permisos)

Autenticación
    └── Usado por: Blog Posts, API REST

Archivos Estáticos
    └── Usado por: Todas las vistas HTML
```

---

**Versión del Documento:** 1.0  
**Fecha:** Octubre 2025  
**Proyecto:** 3D2Y Blog V4

