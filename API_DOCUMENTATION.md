# 📚 DOCUMENTACIÓN DE LA API 3D2Y BLOG

## 📋 Índice
1. [Introducción](#introducción)
2. [Configuración](#configuración)
3. [Autenticación](#autenticación)
4. [Endpoints](#endpoints)
5. [Ejemplos de Uso](#ejemplos-de-uso)
6. [Códigos de Estado](#códigos-de-estado)
7. [Errores](#errores)

---

## 🎯 Introducción

La API REST del blog 3D2Y proporciona acceso completo a todas las funcionalidades del blog a través de endpoints RESTful. Esta API permite gestionar posts, categorías, tags, recursos y comentarios de manera programática.

### Características Principales
- ✅ **CRUD completo** para todos los modelos
- ✅ **Filtrado y búsqueda** avanzada
- ✅ **Paginación** automática
- ✅ **Autenticación** por sesión y básica
- ✅ **Documentación automática** con Swagger/OpenAPI
- ✅ **CORS** configurado para desarrollo
- ✅ **Permisos** granulares por endpoint

### Tecnologías Utilizadas
- **Django REST Framework** - Framework principal de la API
- **drf-spectacular** - Generación automática de documentación OpenAPI
- **django-filter** - Filtrado avanzado de datos
- **django-cors-headers** - Soporte para CORS

---

## ⚙️ Configuración

### URL Base
```
http://localhost:8000/api/
```

### Headers Recomendados
```http
Content-Type: application/json
Accept: application/json
```

### Autenticación
```http
Authorization: Basic <base64_credentials>
# O usar cookies de sesión para autenticación web
```

---

## 🔐 Autenticación

### Tipos de Autenticación Soportados

1. **Autenticación por Sesión** (Recomendado para aplicaciones web)
   - Usar cookies de sesión de Django
   - Ideal para aplicaciones frontend integradas

2. **Autenticación Básica** (Para aplicaciones externas)
   - Enviar credenciales en header Authorization
   - Formato: `Basic <base64(username:password)>`

### Permisos por Endpoint

| Endpoint | Lectura | Escritura | Requiere Autenticación |
|----------|---------|-----------|------------------------|
| Posts | ✅ Público | ✅ Staff | ❌ |
| Categorías | ✅ Público | ✅ Staff | ❌ |
| Tags | ✅ Público | ✅ Staff | ❌ |
| Recursos | ✅ Público | ✅ Staff | ❌ |
| Comentarios | ✅ Público | ✅ Público | ❌ (Crear) / ✅ (Aprobar) |

---

## 🚀 Endpoints

### 📝 Posts

#### Listar Posts
```http
GET /api/posts/
```

**Parámetros de Query:**
- `search` - Búsqueda en título, contenido y resumen
- `categoria` - Filtrar por ID de categoría
- `estado` - Filtrar por estado (borrador, publicado, archivado)
- `ordering` - Ordenar por: fecha_publicacion, titulo, likes, vistas
- `page` - Número de página para paginación

**Respuesta:**
```json
{
    "count": 25,
    "next": "http://localhost:8000/api/posts/?page=2",
    "previous": null,
    "results": [
        {
            "id": 1,
            "titulo": "Mi Primer Post 3D",
            "resumen": "Introducción al mundo 3D...",
            "categoria": {
                "id": 1,
                "nombre": "Tutoriales",
                "color": "#003366"
            },
            "imagen_principal": "/media/posts/post1.jpg",
            "fecha_publicacion": "2024-01-15T10:30:00Z",
            "estado": "publicado",
            "likes": 15,
            "vistas": 120,
            "slug": "mi-primer-post-3d",
            "comentarios_count": 5
        }
    ]
}
```

#### Obtener Post Detallado
```http
GET /api/posts/{id}/
```

**Respuesta:**
```json
{
    "id": 1,
    "titulo": "Mi Primer Post 3D",
    "contenido": "Contenido completo del post...",
    "resumen": "Introducción al mundo 3D...",
    "categoria": {
        "id": 1,
        "nombre": "Tutoriales",
        "color": "#003366"
    },
    "imagen_principal": "/media/posts/post1.jpg",
    "fecha_publicacion": "2024-01-15T10:30:00Z",
    "fecha_actualizacion": "2024-01-16T14:20:00Z",
    "estado": "publicado",
    "likes": 15,
    "vistas": 121,
    "slug": "mi-primer-post-3d",
    "tags": [
        {"id": 1, "nombre": "3D"},
        {"id": 2, "nombre": "Tutorial"}
    ],
    "recursos": [
        {
            "id": 1,
            "tipo": "link",
            "titulo": "Documentación oficial",
            "url": "https://example.com/docs",
            "descripcion": "Enlace a documentación"
        }
    ],
    "comentarios": [
        {
            "id": 1,
            "nombre": "Juan Pérez",
            "email": "juan@example.com",
            "contenido": "Excelente tutorial!",
            "fecha_creacion": "2024-01-15T11:00:00Z",
            "aprobado": true
        }
    ],
    "comentarios_count": 5
}
```

#### Crear Post
```http
POST /api/posts/
```

**Body:**
```json
{
    "titulo": "Nuevo Post 3D",
    "contenido": "Contenido del nuevo post...",
    "resumen": "Resumen del post...",
    "categoria_id": 1,
    "estado": "borrador"
}
```

#### Actualizar Post
```http
PUT /api/posts/{id}/
PATCH /api/posts/{id}/
```

#### Eliminar Post
```http
DELETE /api/posts/{id}/
```

#### Acciones Especiales

**Dar Like a un Post:**
```http
POST /api/posts/{id}/like/
```

**Crear Comentario:**
```http
POST /api/posts/{id}/comentar/
```

**Posts Populares:**
```http
GET /api/posts/populares/
```

**Posts Recientes:**
```http
GET /api/posts/recientes/
```

**Estadísticas del Blog:**
```http
GET /api/posts/estadisticas/
```

### 📂 Categorías

#### Listar Categorías
```http
GET /api/categorias/
```

**Parámetros:**
- `search` - Búsqueda en nombre y descripción
- `ordering` - Ordenar por nombre

#### Obtener Categoría
```http
GET /api/categorias/{id}/
```

#### Crear Categoría
```http
POST /api/categorias/
```

**Body:**
```json
{
    "nombre": "Nueva Categoría",
    "descripcion": "Descripción de la categoría",
    "color": "#FF5733"
}
```

#### Posts de una Categoría
```http
GET /api/categorias/{id}/posts/
```

#### Estadísticas de Categorías
```http
GET /api/categorias/estadisticas/
```

### 🏷️ Tags

#### Listar Tags
```http
GET /api/tags/
```

#### Posts con un Tag Específico
```http
GET /api/tags/{id}/posts/
```

### 📎 Recursos

#### Listar Recursos
```http
GET /api/recursos/
```

**Parámetros:**
- `post` - Filtrar por ID de post
- `tipo` - Filtrar por tipo (link, pdf, imagen, video)

#### Crear Recurso
```http
POST /api/recursos/
```

**Body:**
```json
{
    "post": 1,
    "tipo": "link",
    "titulo": "Enlace útil",
    "url": "https://example.com",
    "descripcion": "Descripción del recurso"
}
```

### 💬 Comentarios

#### Listar Comentarios
```http
GET /api/comentarios/
```

**Parámetros:**
- `post` - Filtrar por ID de post
- `aprobado` - Filtrar por estado de aprobación

#### Crear Comentario
```http
POST /api/comentarios/
```

**Body:**
```json
{
    "post": 1,
    "nombre": "María García",
    "email": "maria@example.com",
    "contenido": "Comentario del usuario"
}
```

#### Aprobar Comentario (Solo Staff)
```http
POST /api/comentarios/{id}/aprobar/
```

---

## 💡 Ejemplos de Uso

### Ejemplo 1: Obtener Posts Publicados con Búsqueda

```bash
curl -X GET "http://localhost:8000/api/posts/?estado=publicado&search=3D&ordering=-fecha_publicacion" \
     -H "Accept: application/json"
```

### Ejemplo 2: Crear un Nuevo Post

```bash
curl -X POST "http://localhost:8000/api/posts/" \
     -H "Content-Type: application/json" \
     -H "Authorization: Basic <base64_credentials>" \
     -d '{
         "titulo": "Nuevo Tutorial 3D",
         "contenido": "Contenido del tutorial...",
         "resumen": "Resumen del tutorial",
         "categoria_id": 1,
         "estado": "publicado"
     }'
```

### Ejemplo 3: Dar Like a un Post

```bash
curl -X POST "http://localhost:8000/api/posts/1/like/" \
     -H "Accept: application/json"
```

### Ejemplo 4: Crear un Comentario

```bash
curl -X POST "http://localhost:8000/api/posts/1/comentar/" \
     -H "Content-Type: application/json" \
     -d '{
         "nombre": "Carlos López",
         "email": "carlos@example.com",
         "contenido": "¡Excelente artículo!"
     }'
```

### Ejemplo 5: Obtener Estadísticas del Blog

```bash
curl -X GET "http://localhost:8000/api/posts/estadisticas/" \
     -H "Accept: application/json"
```

---

## 📊 Códigos de Estado

| Código | Descripción | Uso |
|--------|-------------|-----|
| 200 | OK | Respuesta exitosa |
| 201 | Created | Recurso creado exitosamente |
| 204 | No Content | Operación exitosa sin contenido |
| 400 | Bad Request | Datos de entrada inválidos |
| 401 | Unauthorized | Autenticación requerida |
| 403 | Forbidden | Permisos insuficientes |
| 404 | Not Found | Recurso no encontrado |
| 405 | Method Not Allowed | Método HTTP no permitido |
| 500 | Internal Server Error | Error interno del servidor |

---

## ❌ Errores

### Formato de Error
```json
{
    "error": "Descripción del error",
    "detail": "Detalles adicionales",
    "field_errors": {
        "campo": ["Error específico del campo"]
    }
}
```

### Errores Comunes

#### 400 - Datos Inválidos
```json
{
    "titulo": ["Este campo es requerido."],
    "contenido": ["Este campo no puede estar vacío."]
}
```

#### 401 - No Autenticado
```json
{
    "detail": "Las credenciales de autenticación no se proveyeron."
}
```

#### 403 - Sin Permisos
```json
{
    "detail": "No tienes permisos para realizar esta acción."
}
```

#### 404 - No Encontrado
```json
{
    "detail": "No encontrado."
}
```

---

## 🔧 Documentación Interactiva

### Swagger UI
```
http://localhost:8000/api/swagger/
```

### ReDoc
```
http://localhost:8000/api/redoc/
```

### Documentación DRF
```
http://localhost:8000/api/docs/
```

---

## 🚀 Próximos Pasos

1. **Implementar autenticación JWT** para aplicaciones móviles
2. **Agregar rate limiting** para proteger contra spam
3. **Implementar cache** para mejorar rendimiento
4. **Agregar webhooks** para notificaciones en tiempo real
5. **Implementar versionado de API** para compatibilidad futura

---

## 📞 Soporte

Para soporte técnico o preguntas sobre la API, contacta al equipo de desarrollo.

**Versión de la API:** 1.0.0  
**Última actualización:** Enero 2024













