# GUÍA PARA MANUAL TÉCNICO DE BASE DE DATOS
## Contenido a incluir en tu documento Word/PDF

---

## SECCIÓN 1: INTRODUCCIÓN

### Subsección 1.1: Propósito

**Incluir en tu informe:**

Este manual documenta la estructura, diseño y gestión de la base de datos del sistema 3D2Y Blog V4. Proporciona información detallada sobre las tablas, relaciones, índices y procedimientos de mantenimiento.

### Subsección 1.2: Audiencia

- Administradores de base de datos
- Desarrolladores del sistema
- Personal de mantenimiento técnico

---

## SECCIÓN 2: ARQUITECTURA DE BASE DE DATOS

### Subsección 2.1: Motor de Base de Datos

**Desarrollo:**
- Motor: SQLite 3
- Archivo: db.sqlite3
- Ubicación: Raíz del proyecto
- Características: Autocontenido, serverless, zero-configuration

**Producción (Recomendado):**
- Motor: PostgreSQL 12+
- Cliente: psycopg2
- Características: ACID, concurrencia, escalabilidad

### Subsección 2.2: ORM Utilizado

- **ORM:** Django ORM
- **Versión:** Django 5.2.5
- **Ventajas:**
  - Abstracción de base de datos
  - Migraciones automáticas
  - Protección contra SQL injection
  - Queries optimizadas

---

## SECCIÓN 3: MODELO DE DATOS

### Subsección 3.1: Diagrama Entidad-Relación

**Incluir diagrama ER en tu informe:**

```
┌─────────────────┐
│   Categoría     │
├─────────────────┤
│ id (PK)         │◄─────────┐
│ nombre          │          │
│ descripcion     │          │ 1
│ color           │          │
└─────────────────┘          │
                              │
                              │ N
┌─────────────────────────────┴───┐        ┌──────────────┐
│            Post                 │ N    N │     Tag      │
├─────────────────────────────────┤◄──────►├──────────────┤
│ id (PK)                         │        │ id (PK)      │
│ titulo                          │        │ nombre       │
│ slug (UNIQUE)                   │        └──────────────┘
│ contenido                       │
│ resumen                         │
│ imagen_principal                │
│ categoria_id (FK)               │
│ fecha_creacion                  │
│ fecha_publicacion               │
│ fecha_actualizacion             │
│ estado                          │
│ likes                           │
│ vistas                          │
└────────┬────────────────────────┘
         │ 1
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
│ fecha    │ │ archivo  │
│ aprobado │ │ descripcion
└──────────┘ └──────────┘
```

### Subsección 3.2: Cardinalidad de Relaciones

| Relación | Tipo | Descripción |
|----------|------|-------------|
| Categoría → Post | 1:N | Una categoría tiene muchos posts |
| Post → Tag | N:M | Un post tiene muchos tags, un tag está en muchos posts |
| Post → Comentario | 1:N | Un post tiene muchos comentarios |
| Post → Recurso | 1:N | Un post tiene muchos recursos |

---

## SECCIÓN 4: DICCIONARIO DE DATOS

### Subsección 4.1: Tabla blog_posts_post

**Descripción:** Almacena las publicaciones del blog

| Campo | Tipo | Nulo | Clave | Default | Descripción |
|-------|------|------|-------|---------|-------------|
| id | INTEGER | NO | PK | AUTO_INCREMENT | Identificador único |
| titulo | VARCHAR(200) | NO | - | - | Título del post |
| slug | VARCHAR(200) | NO | UNIQUE | - | URL amigable |
| contenido | TEXT | NO | - | - | Contenido completo |
| resumen | TEXT | NO | - | - | Resumen breve |
| imagen_principal | VARCHAR(100) | SI | - | NULL | Ruta a imagen |
| categoria_id | INTEGER | SI | FK | NULL | Referencia a categoría |
| fecha_creacion | DATETIME | NO | - | NOW() | Fecha de creación |
| fecha_publicacion | DATETIME | SI | - | NULL | Fecha de publicación |
| fecha_actualizacion | DATETIME | NO | - | NOW() | Última actualización |
| estado | VARCHAR(20) | NO | - | 'borrador' | Estado del post |
| likes | INTEGER | NO | - | 0 | Contador de likes |
| vistas | INTEGER | NO | - | 0 | Contador de vistas |

**Índices:**
- PRIMARY KEY: id
- UNIQUE: slug
- INDEX: categoria_id
- INDEX: fecha_publicacion
- INDEX: estado

**Restricciones:**
- estado IN ('borrador', 'publicado', 'archivado')
- categoria_id REFERENCES blog_posts_categoria(id) ON DELETE SET NULL

### Subsección 4.2: Tabla blog_posts_categoria

**Descripción:** Almacena las categorías del blog

| Campo | Tipo | Nulo | Clave | Default | Descripción |
|-------|------|------|-------|---------|-------------|
| id | INTEGER | NO | PK | AUTO_INCREMENT | Identificador único |
| nombre | VARCHAR(100) | NO | UNIQUE | - | Nombre de la categoría |
| descripcion | TEXT | SI | - | NULL | Descripción de la categoría |
| color | VARCHAR(7) | NO | - | '#003366' | Color en hexadecimal |

**Índices:**
- PRIMARY KEY: id
- UNIQUE: nombre

**Restricciones:**
- nombre NOT NULL
- color formato #RRGGBB

### Subsección 4.3: Tabla blog_posts_tag

**Descripción:** Almacena las etiquetas del blog

| Campo | Tipo | Nulo | Clave | Default | Descripción |
|-------|------|------|-------|---------|-------------|
| id | INTEGER | NO | PK | AUTO_INCREMENT | Identificador único |
| nombre | VARCHAR(50) | NO | UNIQUE | - | Nombre del tag |

**Índices:**
- PRIMARY KEY: id
- UNIQUE: nombre

### Subsección 4.4: Tabla blog_posts_post_tags

**Descripción:** Tabla intermedia para relación many-to-many entre Post y Tag

| Campo | Tipo | Nulo | Clave | Default | Descripción |
|-------|------|------|-------|---------|-------------|
| id | INTEGER | NO | PK | AUTO_INCREMENT | Identificador único |
| post_id | INTEGER | NO | FK | - | Referencia a post |
| tag_id | INTEGER | NO | FK | - | Referencia a tag |

**Índices:**
- PRIMARY KEY: id
- UNIQUE: (post_id, tag_id)
- INDEX: post_id
- INDEX: tag_id

**Restricciones:**
- post_id REFERENCES blog_posts_post(id) ON DELETE CASCADE
- tag_id REFERENCES blog_posts_tag(id) ON DELETE CASCADE

### Subsección 4.5: Tabla blog_posts_comentario

**Descripción:** Almacena comentarios de usuarios en posts

| Campo | Tipo | Nulo | Clave | Default | Descripción |
|-------|------|------|-------|---------|-------------|
| id | INTEGER | NO | PK | AUTO_INCREMENT | Identificador único |
| post_id | INTEGER | NO | FK | - | Referencia al post |
| nombre | VARCHAR(100) | NO | - | - | Nombre del comentarista |
| email | VARCHAR(254) | NO | - | - | Email del comentarista |
| contenido | TEXT | NO | - | - | Contenido del comentario |
| fecha_creacion | DATETIME | NO | - | NOW() | Fecha de creación |
| aprobado | BOOLEAN | NO | - | FALSE | Estado de aprobación |

**Índices:**
- PRIMARY KEY: id
- INDEX: post_id
- INDEX: aprobado
- INDEX: fecha_creacion

**Restricciones:**
- post_id REFERENCES blog_posts_post(id) ON DELETE CASCADE
- email formato válido de email
- LENGTH(contenido) >= 10

### Subsección 4.6: Tabla blog_posts_recurso

**Descripción:** Almacena recursos adjuntos a posts

| Campo | Tipo | Nulo | Clave | Default | Descripción |
|-------|------|------|-------|---------|-------------|
| id | INTEGER | NO | PK | AUTO_INCREMENT | Identificador único |
| post_id | INTEGER | NO | FK | - | Referencia al post |
| tipo | VARCHAR(20) | NO | - | - | Tipo de recurso |
| titulo | VARCHAR(200) | NO | - | - | Título del recurso |
| url | VARCHAR(500) | SI | - | NULL | URL del recurso |
| archivo | VARCHAR(100) | SI | - | NULL | Archivo subido |
| descripcion | TEXT | SI | - | NULL | Descripción |

**Índices:**
- PRIMARY KEY: id
- INDEX: post_id
- INDEX: tipo

**Restricciones:**
- post_id REFERENCES blog_posts_post(id) ON DELETE CASCADE
- tipo IN ('link', 'pdf', 'imagen', 'video')

---

## SECCIÓN 5: MIGRACIONES

### Subsección 5.1: Historial de Migraciones

**Incluir tabla:**

| Migración | Descripción | Fecha | Estado |
|-----------|-------------|-------|--------|
| 0001_initial | Creación de tablas base (Post, Categoría, Tag, Recurso) | 2025-10-01 | Aplicada |
| 0002_comentario | Agregar tabla de comentarios | 2025-10-05 | Aplicada |

### Subsección 5.2: Comandos de Migración

**Crear migración:**
```bash
python manage.py makemigrations
```

**Aplicar migraciones:**
```bash
python manage.py migrate
```

**Ver estado de migraciones:**
```bash
python manage.py showmigrations
```

**Revertir migración:**
```bash
python manage.py migrate blog_posts 0001_initial
```

---

## SECCIÓN 6: CONSULTAS SQL COMUNES

### Subsección 6.1: Consultas de Lectura

**Consulta 1: Listar todos los posts publicados**
```sql
SELECT id, titulo, fecha_publicacion, likes, vistas
FROM blog_posts_post
WHERE estado = 'publicado'
ORDER BY fecha_publicacion DESC;
```

**Consulta 2: Posts por categoría**
```sql
SELECT p.id, p.titulo, c.nombre as categoria
FROM blog_posts_post p
LEFT JOIN blog_posts_categoria c ON p.categoria_id = c.id
WHERE c.id = 1 AND p.estado = 'publicado';
```

**Consulta 3: Comentarios aprobados de un post**
```sql
SELECT nombre, email, contenido, fecha_creacion
FROM blog_posts_comentario
WHERE post_id = 1 AND aprobado = 1
ORDER BY fecha_creacion DESC;
```

**Consulta 4: Posts más populares (por likes)**
```sql
SELECT id, titulo, likes, vistas
FROM blog_posts_post
WHERE estado = 'publicado'
ORDER BY likes DESC
LIMIT 10;
```

**Consulta 5: Tags de un post específico**
```sql
SELECT t.id, t.nombre
FROM blog_posts_tag t
INNER JOIN blog_posts_post_tags pt ON t.id = pt.tag_id
WHERE pt.post_id = 1;
```

### Subsección 6.2: Consultas de Estadísticas

**Consulta 6: Total de posts por categoría**
```sql
SELECT c.nombre, COUNT(p.id) as total_posts
FROM blog_posts_categoria c
LEFT JOIN blog_posts_post p ON c.id = p.categoria_id
GROUP BY c.id, c.nombre
ORDER BY total_posts DESC;
```

**Consulta 7: Promedio de likes por categoría**
```sql
SELECT c.nombre, AVG(p.likes) as promedio_likes
FROM blog_posts_categoria c
INNER JOIN blog_posts_post p ON c.id = p.categoria_id
WHERE p.estado = 'publicado'
GROUP BY c.id, c.nombre;
```

**Consulta 8: Posts con más comentarios**
```sql
SELECT p.id, p.titulo, COUNT(c.id) as total_comentarios
FROM blog_posts_post p
LEFT JOIN blog_posts_comentario c ON p.id = c.post_id
WHERE p.estado = 'publicado' AND c.aprobado = 1
GROUP BY p.id, p.titulo
ORDER BY total_comentarios DESC
LIMIT 10;
```

### Subsección 6.3: Consultas de Mantenimiento

**Consulta 9: Eliminar posts antiguos en borrador**
```sql
DELETE FROM blog_posts_post
WHERE estado = 'borrador'
AND fecha_creacion < DATE('now', '-30 days');
```

**Consulta 10: Limpiar comentarios no aprobados antiguos**
```sql
DELETE FROM blog_posts_comentario
WHERE aprobado = 0
AND fecha_creacion < DATE('now', '-7 days');
```

---

## SECCIÓN 7: OPTIMIZACIÓN

### Subsección 7.1: Índices Recomendados

**Incluir tabla:**

| Tabla | Campo(s) | Tipo | Propósito |
|-------|----------|------|-----------|
| blog_posts_post | slug | UNIQUE | Búsqueda rápida por URL |
| blog_posts_post | estado, fecha_publicacion | COMPOSITE | Filtrado de posts publicados |
| blog_posts_post | categoria_id | INDEX | Filtrado por categoría |
| blog_posts_comentario | post_id, aprobado | COMPOSITE | Comentarios de un post |
| blog_posts_post_tags | post_id, tag_id | UNIQUE COMPOSITE | Prevenir duplicados |

### Subsección 7.2: Queries Optimizadas con Django ORM

**Ejemplo 1: Select Related (reducir queries)**
```python
# Ineficiente (N+1 queries)
posts = Post.objects.all()
for post in posts:
    print(post.categoria.nombre)  # Query adicional por cada post

# Eficiente (2 queries)
posts = Post.objects.select_related('categoria').all()
for post in posts:
    print(post.categoria.nombre)  # Sin query adicional
```

**Ejemplo 2: Prefetch Related (relaciones many-to-many)**
```python
# Eficiente
posts = Post.objects.prefetch_related('tags', 'comentarios').all()
```

**Ejemplo 3: Only (seleccionar campos específicos)**
```python
# Solo traer campos necesarios
posts = Post.objects.only('id', 'titulo', 'slug').all()
```

---

## SECCIÓN 8: BACKUP Y RESTAURACIÓN

### Subsección 8.1: Backup de SQLite

**Método 1: Copia simple del archivo**
```bash
# Windows
copy db.sqlite3 backup\db_2025_10_10.sqlite3

# Linux
cp db.sqlite3 backup/db_2025_10_10.sqlite3
```

**Método 2: Usando comando SQLite**
```bash
sqlite3 db.sqlite3 ".backup backup/db_backup.sqlite3"
```

**Método 3: Dump SQL**
```bash
sqlite3 db.sqlite3 ".dump" > backup/backup.sql
```

### Subsección 8.2: Backup de PostgreSQL

**Backup completo:**
```bash
pg_dump -U blog_user -h localhost blog3d2y > backup_complete.sql
```

**Backup comprimido:**
```bash
pg_dump -U blog_user -h localhost blog3d2y | gzip > backup.sql.gz
```

**Backup de solo datos:**
```bash
pg_dump -U blog_user -h localhost --data-only blog3d2y > data_only.sql
```

### Subsección 8.3: Restauración

**SQLite:**
```bash
# Restaurar desde backup
copy backup\db_2025_10_10.sqlite3 db.sqlite3

# Restaurar desde SQL
sqlite3 db.sqlite3 < backup/backup.sql
```

**PostgreSQL:**
```bash
# Restaurar base de datos
psql -U blog_user -h localhost blog3d2y < backup_complete.sql

# Restaurar desde comprimido
gunzip -c backup.sql.gz | psql -U blog_user -h localhost blog3d2y
```

---

## SECCIÓN 9: SEGURIDAD DE LA BASE DE DATOS

### Subsección 9.1: Mejores Prácticas

**Incluir lista:**

1. **Contraseñas:**
   - Usar contraseñas fuertes para usuarios de BD
   - No usar usuario root/postgres en producción
   - Cambiar contraseñas periódicamente

2. **Acceso:**
   - Limitar acceso solo desde localhost en desarrollo
   - Usar SSL/TLS para conexiones remotas
   - Implementar firewall para PostgreSQL

3. **Permisos:**
   - Dar solo permisos necesarios (principio de mínimo privilegio)
   - Usuario de aplicación: SELECT, INSERT, UPDATE, DELETE
   - No dar permisos de CREATE, DROP en producción

4. **Backups:**
   - Realizar backups diarios automáticos
   - Guardar backups en ubicación segura
   - Probar restauración periódicamente

5. **SQL Injection:**
   - Django ORM protege automáticamente
   - Nunca concatenar strings en queries SQL raw
   - Usar parámetros preparados siempre

### Subsección 9.2: Configuración Segura PostgreSQL

**Archivo pg_hba.conf:**
```
# Solo conexiones locales con password
local   all             all                                     md5
host    blog3d2y        blog_user       127.0.0.1/32           md5
```

**Archivo postgresql.conf:**
```
listen_addresses = 'localhost'
ssl = on
```

---

## SECCIÓN 10: MONITOREO Y MANTENIMIENTO

### Subsección 10.1: Tareas de Mantenimiento

**Incluir tabla:**

| Tarea | Frecuencia | Comando/Acción |
|-------|------------|----------------|
| Backup completo | Diario | Usar script de backup |
| Limpiar comentarios no aprobados antiguos | Semanal | Query de limpieza |
| Verificar integridad BD | Mensual | PRAGMA integrity_check (SQLite) |
| Analizar tablas | Mensual | ANALYZE (PostgreSQL) |
| Vacuum | Mensual | VACUUM (PostgreSQL) |
| Revisar logs de errores | Diario | Consultar logs de Django |

### Subsección 10.2: Monitoreo de Rendimiento

**Métricas a monitorear:**
- Tamaño de la base de datos
- Número de conexiones activas
- Tiempo de respuesta de queries
- Uso de índices
- Queries lentas (> 1 segundo)

**Herramientas:**
- Django Debug Toolbar (desarrollo)
- pgAdmin (PostgreSQL)
- DB Browser for SQLite
- Django's logging framework

---

## SECCIÓN 11: ANEXOS

### Subsección 11.1: Script de Creación de BD

**Incluir script completo SQL:**
```sql
-- Este script es generado automáticamente por Django
-- Ver archivo: apps/blog_posts/migrations/0001_initial.py
```

### Subsección 11.2: Diagrama de Dependencias

```
Categoría
    ↓
    Post ← → Tag
    ↓
    ├─ Comentario
    └─ Recurso
```

---

**Versión del Manual:** 1.0  
**Fecha:** Octubre 2025  
**Sistema:** 3D2Y Blog V4


