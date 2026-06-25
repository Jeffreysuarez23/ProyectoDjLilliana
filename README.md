# 📊 Django CRM & Sistema de Inventario de Lonas

Este proyecto es un sistema integral de **Customer Relationship Management (CRM)** fusionado con un sistema de **Control de Inventario de Lonas**, construido desde cero utilizando el framework web **Django** y **Python**.

Está diseñado con una arquitectura segura, interfaces dinámicas de una sola página (SPA) y un estricto control de acceso basado en roles (RBAC).

---

## 🚀 Características Principales

### 👥 1. Sistema de Roles y Autenticación (RBAC)
- Autenticación segura mediante sesiones.
- **Roles:** Administradores (`is_staff`) y Usuarios Regulares.
- Los usuarios regulares pueden ver su perfil, navegar y consultar datos.
- Solo los administradores tienen acceso al CRUD de clientes y gestión del inventario.

### 📇 2. Módulo CRM (Gestión de Clientes)
- Gestión completa (Crear, Leer, Actualizar, Eliminar) de registros de clientes.
- Control detallado de contacto: Nombre, Correo, Teléfono, Dirección, Código Postal.
- Validación estricta mediante Expresiones Regulares (Regex) en el Frontend y Backend.

### 📦 3. Módulo de Inventario (Historial de Lonas)
- Trazabilidad y movimientos de inventario de lonas.
- 4 tipos de movimientos controlados:
  - 📥 **Ingreso**
  - 📤 **Descuento**
  - 🔧 **Ajuste Manual**
  - ❌ **Agotado**
- Cálculo dinámico de stock restante basado en historial.

### ✨ 4. Interfaz Moderna y Reactiva (SPA)
- Diseño basado en temas oscuros modernos (Dark Mode).
- Navegación asíncrona SPA (Single Page Application) vía API Fetch, eliminando recargas de página molestas.
- Sistema de Alertas Dinámicas (Notificaciones flotantes).

---

## 🛡️ Capas de Seguridad Implementadas

1. **Red:** Preparado para HTTPS (`SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`).
2. **Aplicación:** Protección contra XSS y Clickjacking (`SECURE_BROWSER_XSS_FILTER`, `X_FRAME_OPTIONS`).
3. **Servidor:** Auto-expiración de sesiones.
4. **Base de Datos:** Protección contra Inyección SQL mediante el ORM parametrizado de Django.

---

## 🛠️ Stack Tecnológico

- **Backend:** Python 3.10+, Django 4.2 LTS
- **Base de Datos:** MariaDB / MySQL (mediante PyMySQL)
- **Frontend:** HTML5, Vanilla JavaScript, Bootstrap 5, CSS3 Custom Properties
- **Documentación UML:** PlantUML

---

## ⚙️ Instalación y Despliegue Local

### Requisitos Previos
- Python 3.10+
- XAMPP (Apache y MySQL activados)

### Pasos de Instalación

1. **Clonar repositorio:**
   ```bash
   git clone https://github.com/TU-USUARIO/ProyectoDjLilliana.git
   cd ProyectoDjLilliana
   ```

2. **Crear base de datos en MariaDB/MySQL:**
   - Abre phpMyAdmin (`http://localhost/phpmyadmin`).
   - Crea una base de datos vacía llamada `proyecto-viernes`.

3. **Activar Entorno Virtual:**
   ```powershell
   # En Windows PowerShell
   .\myenv\Scripts\activate
   ```

4. **Instalar Dependencias:**
   ```powershell
   pip install -r requirements.txt
   ```

5. **Aplicar Migraciones Estructurales:**
   ```powershell
   cd dcrm
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Crear un Superusuario (Administrador):**
   ```powershell
   python manage.py createsuperuser
   ```

7. **Arrancar el servidor:**
   ```powershell
   python manage.py runserver
   ```
   Accede a `http://localhost:8000` en tu navegador de preferencia.

---

## 📐 Diagramas UML
Los modelos de arquitectura y lógica del negocio se encuentran en la carpeta `/diagramas_uml/` en formato PlantUML (`.puml`). Se incluyen:
- Casos de Uso
- Modelo Entidad Relación (BD)
- Diagrama de Secuencia (Flujo CRUD)
- Diagrama de Clases
- Diagrama de Estados (Lonas)

---
*Desarrollado como proyecto académico de grado - Arquitectura y Calidad de Software.*
