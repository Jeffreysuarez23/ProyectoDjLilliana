# 📝 Bitácora de Trabajo 1: Inicio y Configuración Base

**Fecha de Inicio:** Hace 5 días
**Fase del Proyecto:** Configuración e Inicialización

### 🎯 Objetivos de la Sesión
- Configurar el entorno de trabajo inicial para Django.
- Diseñar la base de datos para la gestión de clientes (Record).
- Levantar la aplicación web base.

### 🛠️ Tareas Realizadas
1. **Configuración de Entorno Virtual:** Creación del entorno `myenv` para aislar las dependencias del proyecto.
2. **Instalación de Dependencias:** Instalación de Django 4.2.11 y el conector de base de datos PyMySQL.
3. **Estructura del Proyecto:** Ejecución de `django-admin startproject dcrm` y creación de la aplicación `website`.
4. **Configuración de Base de Datos:** Integración con MySQL en XAMPP modificando el archivo `settings.py`.
5. **Creación del Modelo:** Desarrollo de la clase `Record` en `models.py` con atributos: Nombre, Apellido, Correo, Teléfono, Dirección, etc.
6. **Migraciones:** Ejecución de `makemigrations` y `migrate` para reflejar la estructura en MariaDB.

### ⚠️ Problemas Encontrados y Soluciones
- **Problema:** El módulo nativo `mariadb` daba error de compilación C++ en Windows.
- **Solución:** Se sustituyó por `PyMySQL` insertando un parche (`install_as_MySQLdb()`) en el archivo `__init__.py` de la carpeta principal.

### ✅ Próximos Pasos
- Construir los formularios y las plantillas base (HTML) para la recolección de datos de clientes.
