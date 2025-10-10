# 📚 CONTROL DE VERSIONES - 3D2Y BLOG V4

## 🎯 Información del Repositorio

**Proyecto:** 3D2Y Blog - Sistema de Gestión de Blog con API REST  
**Versión:** 4.0  
**Fecha de Inicio:** Octubre 2025  
**Sistema de Control:** Git + GitHub

---

## 📦 Estructura del Repositorio

```
3D2Y_BLOG_V4/
├── apps/              # Aplicaciones Django (blog_posts, api)
├── my_3D2Y_blog/      # Configuración principal del proyecto
├── settings/          # Configuraciones por ambiente
├── templates/         # Templates HTML
├── static/            # Archivos estáticos (CSS, JS, imágenes)
├── requirements.txt   # Dependencias del proyecto
├── manage.py          # Gestor de Django
└── README.md          # Documentación principal
```

---

## 🌿 Estrategia de Ramas

### **Rama Principal**
- `main` - Código estable y en producción

### **Ramas de Trabajo (Futuras)**
- `develop` - Desarrollo activo
- `feature/*` - Nuevas funcionalidades
- `hotfix/*` - Correcciones urgentes

---

## 📝 Historial de Commits

### **Versión 1.0 (Inicial)**
- ✅ Estructura base del proyecto Django
- ✅ Módulo de blog posts
- ✅ Sistema de categorías y tags
- ✅ API REST completa con Django REST Framework
- ✅ Sistema de comentarios
- ✅ Búsqueda avanzada
- ✅ Panel administrativo
- ✅ Documentación de API (Swagger/OpenAPI)
- ✅ Pruebas unitarias

---

## 🏷️ Tags de Versión

| Tag | Fecha | Descripción |
|-----|-------|-------------|
| v1.0 | Oct 2025 | Versión inicial - Sistema completo |

---

## 📋 Comandos Git Útiles

### **Comandos Básicos**
```bash
# Ver estado del repositorio
git status

# Ver historial de commits
git log --oneline

# Ver cambios realizados
git diff

# Ver ramas
git branch -a
```

### **Crear Commits**
```bash
# Agregar archivos específicos
git add archivo.py

# Agregar todos los cambios
git add .

# Hacer commit
git commit -m "Descripción del cambio"
```

### **Sincronizar con Remoto**
```bash
# Subir cambios
git push origin main

# Descargar cambios
git pull origin main

# Ver repositorios remotos
git remote -v
```

### **Trabajar con Ramas**
```bash
# Crear nueva rama
git checkout -b nueva-rama

# Cambiar de rama
git checkout main

# Fusionar rama
git merge nombre-rama
```

---

## 🔄 Workflow de Desarrollo

1. **Clonar el repositorio**
   ```bash
   git clone [URL_DEL_REPOSITORIO]
   cd 3D2Y_BLOG_V4
   ```

2. **Crear entorno virtual**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

4. **Realizar cambios y commit**
   ```bash
   git add .
   git commit -m "Descripción del cambio"
   git push origin main
   ```

---

## 📊 Estadísticas del Proyecto

- **Lenguaje Principal:** Python 3.x
- **Framework:** Django 5.2.5
- **Archivos Python:** 20+
- **Líneas de Código:** 2000+
- **Módulos:** 2 (blog_posts, api)
- **Pruebas:** 25+ test cases

---

## 🔐 Archivos Excluidos (.gitignore)

Los siguientes archivos NO se incluyen en el repositorio:
- `venv/` - Entorno virtual
- `__pycache__/` - Archivos compilados de Python
- `db.sqlite3` - Base de datos de desarrollo
- `.env` - Variables de entorno sensibles
- `*.log` - Archivos de log
- Archivos de IDE (.vscode/, .idea/)

---

## 👥 Colaboradores

- **Desarrollador Principal:** [Tu nombre]
- **Proyecto:** Sistema de Blog 3D2Y

---

## 📄 Licencia

Este proyecto es parte de un trabajo académico.

---

## 🚀 Despliegue

### **Repositorio Remoto**
- **Plataforma:** GitHub
- **URL:** https://github.com/Paracelso22/3D2Y-BLOG-V4
- **Usuario:** Paracelso22

### **Aplicación Desplegada**
- **Plataforma:** [PythonAnywhere / Railway / Heroku]
- **URL:** [Se actualizará después del despliegue]

---

## 📞 Contacto

Para más información sobre el control de versiones de este proyecto, consulta el README.md principal o contacta al desarrollador.

---

**Última actualización:** Octubre 2025

