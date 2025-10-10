# 🚀 API REST - 3D2Y Blog MVP V3

## 📋 Descripción

Esta API REST proporciona acceso completo a todas las funcionalidades del blog 3D2Y a través de endpoints RESTful. Desarrollada con Django REST Framework, incluye documentación automática con Swagger/OpenAPI.

## 🎯 Características

- ✅ **CRUD completo** para todos los modelos
- ✅ **Filtrado y búsqueda** avanzada
- ✅ **Paginación** automática
- ✅ **Autenticación** por sesión y básica
- ✅ **Documentación automática** con Swagger/OpenAPI
- ✅ **CORS** configurado para desarrollo
- ✅ **Permisos** granulares por endpoint
- ✅ **Pruebas unitarias** completas

## 🛠️ Instalación

### 1. Clonar el repositorio
```bash
git clone <url-del-repositorio>
cd 3D2Y_BLOG_MVP_V3
```

### 2. Crear entorno virtual
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/macOS
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno
```bash
cp env.example .env
# Editar .env con tus configuraciones
```

### 5. Ejecutar migraciones
```bash
python manage.py migrate
```

### 6. Crear superusuario (opcional)
```bash
python manage.py createsuperuser
```

### 7. Ejecutar el servidor
```bash
python manage.py runserver
```

## 🌐 URLs de la API

### URL Base
```
http://localhost:8000/api/
```

### Endpoints Principales

| Endpoint | Descripción | Métodos |
|----------|-------------|---------|
| `/api/posts/` | Gestión de posts | GET, POST |
| `/api/categorias/` | Gestión de categorías | GET, POST |
| `/api/tags/` | Gestión de tags | GET, POST |
| `/api/recursos/` | Gestión de recursos | GET, POST |
| `/api/comentarios/` | Gestión de comentarios | GET, POST |

### Documentación Interactiva

| URL | Descripción |
|-----|-------------|
| `http://localhost:8000/api/swagger/` | Swagger UI |
| `http://localhost:8000/api/redoc/` | ReDoc |
| `http://localhost:8000/api/docs/` | Documentación DRF |

## 🔐 Autenticación

### Tipos Soportados

1. **Autenticación por Sesión** (Recomendado para aplicaciones web)
   ```http
   # Usar cookies de sesión de Django
   ```

2. **Autenticación Básica** (Para aplicaciones externas)
   ```http
   Authorization: Basic <base64(username:password)>
   ```

### Permisos por Endpoint

| Endpoint | Lectura | Escritura | Requiere Auth |
|----------|---------|-----------|---------------|
| Posts | ✅ Público | ✅ Staff | ❌ |
| Categorías | ✅ Público | ✅ Staff | ❌ |
| Tags | ✅ Público | ✅ Staff | ❌ |
| Recursos | ✅ Público | ✅ Staff | ❌ |
| Comentarios | ✅ Público | ✅ Público | ❌ (Crear) / ✅ (Aprobar) |

## 📝 Ejemplos de Uso

### 1. Obtener Posts Publicados
```bash
curl -X GET "http://localhost:8000/api/posts/?estado=publicado" \
     -H "Accept: application/json"
```

### 2. Crear un Nuevo Post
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

### 3. Dar Like a un Post
```bash
curl -X POST "http://localhost:8000/api/posts/1/like/" \
     -H "Accept: application/json"
```

### 4. Crear un Comentario
```bash
curl -X POST "http://localhost:8000/api/posts/1/comentar/" \
     -H "Content-Type: application/json" \
     -d '{
         "nombre": "Carlos López",
         "email": "carlos@example.com",
         "contenido": "¡Excelente artículo!"
     }'
```

### 5. Obtener Estadísticas del Blog
```bash
curl -X GET "http://localhost:8000/api/posts/estadisticas/" \
     -H "Accept: application/json"
```

## 🧪 Pruebas

### Ejecutar todas las pruebas
```bash
python manage.py test apps.api
```

### Ejecutar pruebas específicas
```bash
python manage.py test apps.api.tests.PostAPITestCase
```

### Cobertura de pruebas
```bash
coverage run --source='.' manage.py test apps.api
coverage report
coverage html
```

## 📊 Estructura del Proyecto

```
apps/api/
├── __init__.py
├── apps.py              # Configuración de la app
├── serializers.py       # Serializers para los modelos
├── urls.py             # URLs de la API
├── views.py            # ViewSets y vistas
└── tests.py            # Pruebas unitarias
```

## 🔧 Configuración Avanzada

### Variables de Entorno
```bash
# .env
DJANGO_ENVIRONMENT=development
SECRET_KEY=tu_clave_secreta
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Configuración de CORS
```python
# settings/base.py
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]
```

### Configuración de DRF
```python
# settings/base.py
REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],
}
```

## 🚀 Despliegue

### Producción
1. Configurar `DEBUG=False`
2. Configurar base de datos PostgreSQL
3. Configurar variables de entorno de producción
4. Ejecutar `python manage.py collectstatic`
5. Configurar servidor web (nginx + gunicorn)

### Docker (Opcional)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

## 📚 Documentación Completa

Para documentación detallada de todos los endpoints, consulta:
- [API_DOCUMENTATION.md](API_DOCUMENTATION.md) - Documentación completa
- [http://localhost:8000/api/swagger/](http://localhost:8000/api/swagger/) - Swagger UI
- [http://localhost:8000/api/redoc/](http://localhost:8000/api/redoc/) - ReDoc

## 🤝 Contribución

1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crea un Pull Request

## 📞 Soporte

Para soporte técnico o preguntas sobre la API:
- Crear un issue en el repositorio
- Contactar al equipo de desarrollo

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

---

**Versión:** 1.0.0  
**Última actualización:** Enero 2024  
**Desarrollado con:** Django REST Framework













