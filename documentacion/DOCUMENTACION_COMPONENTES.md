# DOCUMENTACIÓN DE COMPONENTES DEL SISTEMA
## 3D2Y BLOG V4

---

## ÍNDICE

1. [Componente: Modelos de Datos](#componente-modelos-de-datos)
2. [Componente: Formularios](#componente-formularios)
3. [Componente: Vistas y ViewSets](#componente-vistas-y-viewsets)
4. [Componente: Templates](#componente-templates)
5. [Diagrama de Relaciones](#diagrama-de-relaciones)

---

## COMPONENTE: MODELOS DE DATOS

### Descripción General
Los modelos definen la estructura de datos del sistema y sus relaciones. Utilizan el ORM de Django para interactuar con la base de datos.

### Ubicación
`apps/blog_posts/models.py`

### Modelos Implementados

#### 1. Modelo Post

**Propósito:** Almacenar publicaciones del blog

**Estructura de Base de Datos:**
```sql
CREATE TABLE blog_posts_post (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo VARCHAR(200) NOT NULL,
    slug VARCHAR(200) UNIQUE NOT NULL,
    contenido TEXT NOT NULL,
    resumen TEXT NOT NULL,
    imagen_principal VARCHAR(100),
    categoria_id INTEGER,
    fecha_creacion DATETIME NOT NULL,
    fecha_publicacion DATETIME,
    fecha_actualizacion DATETIME NOT NULL,
    estado VARCHAR(20) NOT NULL,
    likes INTEGER DEFAULT 0,
    vistas INTEGER DEFAULT 0,
    FOREIGN KEY (categoria_id) REFERENCES blog_posts_categoria(id)
);
```

**Validaciones:**
- `titulo`: Obligatorio, máximo 200 caracteres
- `contenido`: Obligatorio, sin límite
- `resumen`: Obligatorio, sin límite
- `slug`: Único, generado automáticamente si no se provee
- `estado`: Debe ser uno de: 'borrador', 'publicado', 'archivado'

**Relaciones:**
- **ManyToOne** con Categoría (muchos posts, una categoría)
- **ManyToMany** con Tag (muchos posts, muchos tags)
- **OneToMany** con Comentario (un post, muchos comentarios)
- **OneToMany** con Recurso (un post, muchos recursos)

**Métodos Personalizados:**

```python
def save(self, *args, **kwargs):
    """
    Entrada: self (instancia Post)
    Proceso: Genera slug si no existe usando slugify
    Salida: Post guardado en BD
    """
    if not self.slug:
        self.slug = slugify(self.titulo)
    super().save(*args, **kwargs)

def __str__(self):
    """
    Entrada: self
    Salida: String con el título del post
    """
    return self.titulo
```

**Índices de Base de Datos:**
- Primary Key: `id`
- Unique: `slug`
- Foreign Key: `categoria_id`
- Indexes: `fecha_publicacion`, `estado`

#### 2. Modelo Categoría

**Propósito:** Organizar posts en categorías temáticas

**Estructura de Base de Datos:**
```sql
CREATE TABLE blog_posts_categoria (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre VARCHAR(100) UNIQUE NOT NULL,
    descripcion TEXT,
    color VARCHAR(7) DEFAULT '#003366'
);
```

**Validaciones:**
- `nombre`: Obligatorio, único, máximo 100 caracteres
- `color`: Formato hexadecimal #RRGGBB

**Relaciones:**
- **OneToMany** con Post (una categoría, muchos posts)

**Datos de Entrada Típicos:**
```python
{
    "nombre": "Tutoriales",
    "descripcion": "Guías paso a paso sobre impresión 3D",
    "color": "#003366"
}
```

**Datos de Salida:**
```python
{
    "id": 1,
    "nombre": "Tutoriales",
    "descripcion": "Guías paso a paso sobre impresión 3D",
    "color": "#003366",
    "post_count": 15  # Calculado dinámicamente
}
```

#### 3. Modelo Tag

**Propósito:** Etiquetar posts para clasificación flexible

**Estructura de Base de Datos:**
```sql
CREATE TABLE blog_posts_tag (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE blog_posts_post_tags (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    post_id INTEGER,
    tag_id INTEGER,
    FOREIGN KEY (post_id) REFERENCES blog_posts_post(id),
    FOREIGN KEY (tag_id) REFERENCES blog_posts_tag(id)
);
```

**Validaciones:**
- `nombre`: Obligatorio, único, máximo 50 caracteres

**Relaciones:**
- **ManyToMany** con Post a través de tabla intermedia

#### 4. Modelo Comentario

**Propósito:** Almacenar comentarios de usuarios en posts

**Estructura de Base de Datos:**
```sql
CREATE TABLE blog_posts_comentario (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    post_id INTEGER NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(254) NOT NULL,
    contenido TEXT NOT NULL,
    fecha_creacion DATETIME NOT NULL,
    aprobado BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (post_id) REFERENCES blog_posts_post(id)
);
```

**Validaciones:**
- `nombre`: Obligatorio, máximo 100 caracteres
- `email`: Obligatorio, formato email válido
- `contenido`: Obligatorio, mínimo 10 caracteres
- `aprobado`: Por defecto False (requiere moderación)

**Relaciones:**
- **ManyToOne** con Post (muchos comentarios, un post)

**Proceso de Moderación:**
```
1. Usuario crea comentario (aprobado=False)
2. Admin revisa en panel administrativo
3. Admin aprueba/rechaza comentario
4. Si aprobado=True, se muestra públicamente
```

#### 5. Modelo Recurso

**Propósito:** Adjuntar recursos adicionales a posts

**Estructura de Base de Datos:**
```sql
CREATE TABLE blog_posts_recurso (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    post_id INTEGER NOT NULL,
    tipo VARCHAR(20) NOT NULL,
    titulo VARCHAR(200) NOT NULL,
    url VARCHAR(500),
    archivo VARCHAR(100),
    descripcion TEXT,
    FOREIGN KEY (post_id) REFERENCES blog_posts_post(id)
);
```

**Validaciones:**
- `tipo`: Debe ser uno de: 'link', 'pdf', 'imagen', 'video'
- `titulo`: Obligatorio, máximo 200 caracteres
- `url`: Opcional, formato URL válido
- `archivo`: Opcional, archivo subido

**Relaciones:**
- **ManyToOne** con Post (muchos recursos, un post)

---

## COMPONENTE: FORMULARIOS

### Descripción General
Los formularios manejan la validación y procesamiento de datos de entrada del usuario.

### Ubicación
Integrados en vistas (apps/blog_posts/views.py)

### Formularios Implementados

#### 1. Formulario de Comentario

**Propósito:** Capturar comentarios de usuarios

**Campos:**
```python
{
    "nombre": {
        "tipo": "CharField",
        "max_length": 100,
        "required": True,
        "widget": "TextInput"
    },
    "email": {
        "tipo": "EmailField",
        "required": True,
        "widget": "EmailInput",
        "validators": ["email_validator"]
    },
    "contenido": {
        "tipo": "TextField",
        "min_length": 10,
        "required": True,
        "widget": "Textarea"
    }
}
```

**Validaciones:**
- Nombre: No vacío, máximo 100 caracteres
- Email: Formato válido (usuario@dominio.com)
- Contenido: Mínimo 10 caracteres

**Datos de Entrada Esperados:**
```python
POST /blog/mi-post/
{
    "nombre": "Juan Pérez",
    "email": "juan@example.com",
    "contenido": "Excelente artículo, muy informativo!"
}
```

**Procesamiento:**
```python
1. Recibir datos POST
2. Validar formato de campos
3. Limpiar datos (sanitización)
4. Crear objeto Comentario (aprobado=False)
5. Guardar en base de datos
6. Retornar confirmación al usuario
```

**Datos de Salida:**
```python
{
    "success": True,
    "message": "Comentario enviado y pendiente de aprobación",
    "comentario_id": 123
}
```

#### 2. Formulario de Creación Rápida de Post

**Propósito:** Permitir a admins crear posts rápidamente

**Campos:**
```python
{
    "titulo": {
        "tipo": "CharField",
        "max_length": 200,
        "required": True
    },
    "contenido": {
        "tipo": "TextField",
        "min_length": 50,
        "required": True
    },
    "categoria": {
        "tipo": "ForeignKey",
        "required": False,
        "choices": "Categorías existentes"
    }
}
```

**Validaciones:**
- Título: Obligatorio, no vacío
- Contenido: Mínimo 50 caracteres
- Usuario: Debe ser staff/admin

**Datos de Entrada:**
```python
POST /admin-dashboard/quick-post/
{
    "titulo": "Nuevo Tutorial de Impresión 3D",
    "contenido": "En este tutorial aprenderás...",
    "categoria": 1
}
```

**Datos de Salida:**
```python
{
    "success": True,
    "post_id": 45,
    "redirect": "/admin-dashboard/"
}
```

#### 3. Formulario de Búsqueda

**Propósito:** Buscar posts por término

**Campos:**
```python
{
    "q": {
        "tipo": "CharField",
        "max_length": 200,
        "required": True,
        "min_length": 3
    }
}
```

**Datos de Entrada:**
```python
GET /search/?q=impresion+3d
```

**Procesamiento:**
```python
1. Recibir término de búsqueda
2. Buscar en titulo, contenido y resumen
3. Filtrar solo posts publicados
4. Ordenar por relevancia
5. Paginar resultados
```

**Datos de Salida:**
```python
{
    "query": "impresion 3d",
    "results": [Post, Post, Post],
    "total": 15,
    "page": 1
}
```

---

## COMPONENTE: VISTAS Y VIEWSETS

### Descripción General
Las vistas procesan las peticiones HTTP y retornan respuestas. Los ViewSets son vistas especializadas para la API REST.

### Vistas del Blog

#### Vista: home

**Archivo:** `apps/blog_posts/views.py`

**Tipo:** Function-based view

**Flujo de Datos:**
```
1. Request GET / -> Vista home()
2. Consultar últimos 3 posts publicados
3. Consultar todas las categorías
4. Preparar contexto
5. Renderizar template 'home.html'
6. Retornar HTML response
```

**Entrada:**
```python
request: HttpRequest object
- method: GET
- user: User object (puede ser AnonymousUser)
- GET: QueryDict vacío
```

**Salida:**
```python
HttpResponse con HTML
- template: 'blog_posts/home.html'
- context: {
    'posts_recientes': QuerySet[Post, Post, Post],
    'categorias': QuerySet[Categoria, ...],
}
- status_code: 200
```

#### Vista: blog_detail

**Tipo:** Function-based view

**Flujo de Datos:**
```
1. Request GET/POST /blog/<slug>/
2. Buscar Post por slug
3. Incrementar contador de vistas
4. Si POST: Procesar comentario
5. Obtener comentarios aprobados
6. Obtener recursos del post
7. Renderizar template
8. Retornar response
```

**Entrada (GET):**
```python
request: HttpRequest
- method: GET
- path: /blog/mi-primer-post/
slug: "mi-primer-post"
```

**Entrada (POST - Comentar):**
```python
request: HttpRequest
- method: POST
- POST: {
    'nombre': 'Juan',
    'email': 'juan@example.com',
    'contenido': 'Excelente!'
}
slug: "mi-primer-post"
```

**Procesamiento:**
```python
1. post = Post.objects.get(slug=slug, estado='publicado')
2. post.vistas += 1
3. post.save()
4. comentarios = post.comentarios.filter(aprobado=True)
5. recursos = post.recursos.all()
6. if request.method == 'POST':
    6.1. Validar datos del formulario
    6.2. Crear Comentario(aprobado=False)
    6.3. Guardar en BD
    6.4. Mensaje de éxito
```

**Salida:**
```python
HttpResponse con HTML
- template: 'blog_posts/blog_detail.html'
- context: {
    'post': Post object,
    'comentarios': QuerySet[Comentario, ...],
    'recursos': QuerySet[Recurso, ...],
    'posts_relacionados': QuerySet[Post, Post, Post]
}
```

### ViewSets de la API

#### ViewSet: PostViewSet

**Archivo:** `apps/api/views.py`

**Tipo:** ModelViewSet de Django REST Framework

**Configuración:**
```python
queryset = Post.objects.all()
serializer_class = PostSerializer
permission_classes = [IsStaffOrReadOnly]
filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
filterset_fields = ['categoria', 'estado']
search_fields = ['titulo', 'contenido', 'resumen']
ordering_fields = ['fecha_publicacion', 'titulo', 'likes', 'vistas']
```

**Acción: list**

**Entrada:**
```python
GET /api/posts/?search=3d&categoria=1&ordering=-fecha_publicacion&page=2
```

**Procesamiento:**
```python
1. Obtener QuerySet base (todos los posts)
2. Aplicar filtros:
   - search='3d': Buscar en titulo/contenido/resumen
   - categoria=1: Filtrar por categoria_id
   - ordering='-fecha_publicacion': Ordenar desc
3. Paginar resultados (10 por página)
4. Serializar datos
5. Retornar JSON
```

**Salida:**
```json
{
    "count": 25,
    "next": "http://localhost:8000/api/posts/?page=3",
    "previous": "http://localhost:8000/api/posts/?page=1",
    "results": [
        {
            "id": 15,
            "titulo": "Tutorial 3D",
            "slug": "tutorial-3d",
            "resumen": "...",
            "categoria": {"id": 1, "nombre": "Tutoriales"},
            "fecha_publicacion": "2025-10-10T10:00:00Z",
            "likes": 10,
            "vistas": 50
        }
    ]
}
```

**Acción Personalizada: like**

**Entrada:**
```python
POST /api/posts/5/like/
Authorization: Basic <credentials>
```

**Procesamiento:**
```python
@action(detail=True, methods=['post'])
def like(self, request, pk=None):
    post = self.get_object()  # Obtener post por pk
    post.likes += 1           # Incrementar contador
    post.save()               # Guardar
    return Response({
        'message': 'Like agregado',
        'likes': post.likes
    })
```

**Salida:**
```json
{
    "message": "Like agregado",
    "likes": 11
}
```

---

## COMPONENTE: TEMPLATES

### Descripción General
Los templates son archivos HTML con el lenguaje de plantillas de Django que generan la interfaz de usuario.

### Ubicación
`templates/`

### Estructura de Herencia

```
base.html (Template base)
├── blog_posts/home.html
├── blog_posts/blog_list.html
├── blog_posts/blog_detail.html
├── blog_posts/search_results.html
├── blog_posts/admin_dashboard.html
└── blog_posts/posts_por_categoria.html
```

### Template Base: base.html

**Propósito:** Estructura HTML común para todas las páginas

**Bloques Definidos:**
```django
{% block title %}{% endblock %}
{% block extra_css %}{% endblock %}
{% block content %}{% endblock %}
{% block extra_js %}{% endblock %}
```

**Datos de Entrada (Context):**
```python
{
    "user": User object,
    "categorias": QuerySet[Categoria, ...],  # Via context processor
}
```

**Elementos Comunes:**
- Header con navegación
- Sidebar con categorías
- Footer
- Enlaces a archivos estáticos (CSS, JS)

### Template: blog_detail.html

**Propósito:** Mostrar un post completo con comentarios

**Bloques Usados:**
```django
{% extends "base.html" %}
{% block title %}{{ post.titulo }}{% endblock %}
{% block content %}...{% endblock %}
```

**Datos de Entrada (Context):**
```python
{
    "post": Post object {
        "id": 5,
        "titulo": "Mi Post",
        "contenido": "...",
        "categoria": Categoria object,
        "tags": [Tag, Tag],
        "fecha_publicacion": datetime,
        "likes": 10,
        "vistas": 50,
    },
    "comentarios": [
        Comentario object {
            "nombre": "Juan",
            "contenido": "...",
            "fecha_creacion": datetime,
        },
        ...
    ],
    "recursos": [
        Recurso object {
            "tipo": "link",
            "titulo": "...",
            "url": "...",
        },
        ...
    ],
    "user": User object
}
```

**Secciones Renderizadas:**

1. **Header del Post**
```html
<h1>{{ post.titulo }}</h1>
<p>{{ post.fecha_publicacion|date:"d M Y" }}</p>
<span>{{ post.categoria.nombre }}</span>
```

2. **Contenido del Post**
```html
<div class="content">
    {{ post.contenido|safe }}
</div>
```

3. **Estadísticas**
```html
<div class="stats">
    <span>Likes: {{ post.likes }}</span>
    <span>Vistas: {{ post.vistas }}</span>
</div>
```

4. **Tags**
```html
{% for tag in post.tags.all %}
    <span class="tag">{{ tag.nombre }}</span>
{% endfor %}
```

5. **Recursos**
```html
{% for recurso in recursos %}
    <a href="{{ recurso.url }}">{{ recurso.titulo }}</a>
{% endfor %}
```

6. **Comentarios**
```html
{% for comentario in comentarios %}
    <div class="comment">
        <strong>{{ comentario.nombre }}</strong>
        <p>{{ comentario.contenido }}</p>
        <small>{{ comentario.fecha_creacion|date:"d M Y H:i" }}</small>
    </div>
{% endfor %}
```

7. **Formulario de Comentario**
```html
<form method="post">
    {% csrf_token %}
    <input name="nombre" required>
    <input name="email" type="email" required>
    <textarea name="contenido" required></textarea>
    <button type="submit">Enviar</button>
</form>
```

**Salida HTML Generada:**
- HTML completo con todos los datos del post
- Formulario funcional para comentarios
- Estilos aplicados desde global.css
- JavaScript interactivo desde script.js

### Template: admin_dashboard.html

**Datos de Entrada:**
```python
{
    "total_posts": 50,
    "posts_publicados": 35,
    "posts_borrador": 15,
    "total_categorias": 8,
    "posts_recientes": [Post, Post, Post]
}
```

**Secciones:**
1. Tarjetas con estadísticas
2. Lista de posts recientes
3. Acciones rápidas (crear post, gestionar posts)

---

## DIAGRAMA DE RELACIONES

### Relaciones entre Modelos

```
Categoría (1) ----< (N) Post
    |
    └─ OneToMany: Una categoría tiene muchos posts

Post (N) >----< (N) Tag
    |
    └─ ManyToMany: Un post tiene muchos tags, un tag está en muchos posts

Post (1) ----< (N) Comentario
    |
    └─ OneToMany: Un post tiene muchos comentarios

Post (1) ----< (N) Recurso
    |
    └─ OneToMany: Un post tiene muchos recursos
```

### Diagrama ER (Entity-Relationship)

```
┌─────────────────┐
│   Categoría     │
├─────────────────┤
│ id (PK)         │
│ nombre          │
│ descripcion     │
│ color           │
└────────┬────────┘
         │ 1
         │
         │ N
┌────────▼────────┐        ┌──────────────┐
│      Post       │ N    N │     Tag      │
├─────────────────┤◄──────►├──────────────┤
│ id (PK)         │        │ id (PK)      │
│ titulo          │        │ nombre       │
│ slug (UNIQUE)   │        └──────────────┘
│ contenido       │
│ resumen         │
│ categoria_id(FK)│
│ fecha_creacion  │
│ estado          │
│ likes           │
│ vistas          │
└────────┬────────┘
         │ 1
         │
    ┌────┴────┐
    │ N       │ N
    ▼         ▼
┌──────────┐ ┌──────────┐
│Comentario│ │ Recurso  │
├──────────┤ ├──────────┤
│ id (PK)  │ │ id (PK)  │
│ post_id  │ │ post_id  │
│ nombre   │ │ tipo     │
│ email    │ │ titulo   │
│ contenido│ │ url      │
│ aprobado │ │ archivo  │
└──────────┘ └──────────┘
```

### Flujo de Datos en una Petición Típica

```
Usuario -> HTTP Request -> Django URL Router
    ↓
    └→ View/ViewSet
        ↓
        └→ ORM Query -> Modelo -> Base de Datos
            ↓
            └→ QuerySet/Objects
                ↓
                └→ Serializer/Template
                    ↓
                    └→ JSON/HTML Response -> Usuario
```

### Ejemplo Concreto: Ver Detalle de Post

```
1. GET /blog/mi-post/
   ↓
2. urls.py: Ruta 'blog/<slug:slug>/' -> blog_detail view
   ↓
3. blog_detail(request, slug='mi-post')
   ↓
4. Post.objects.get(slug='mi-post', estado='publicado')
   ↓
5. SQL: SELECT * FROM blog_posts_post WHERE slug='mi-post'
   ↓
6. Post object retornado
   ↓
7. post.comentarios.filter(aprobado=True)
   ↓
8. SQL: SELECT * FROM blog_posts_comentario WHERE post_id=5 AND aprobado=1
   ↓
9. QuerySet[Comentario, ...]
   ↓
10. Context = {'post': post, 'comentarios': comentarios}
    ↓
11. render(request, 'blog_detail.html', context)
    ↓
12. HTML Response enviado al navegador
```

---

**Versión del Documento:** 1.0  
**Fecha:** Octubre 2025  
**Proyecto:** 3D2Y Blog V4

