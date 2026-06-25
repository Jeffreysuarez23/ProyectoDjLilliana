# 📊 Django CRM & Sistema de Inventario de Lonas

¡Bienvenido al proyecto **Django CRM (DCRM)**! Este es un sistema de gestión desarrollado en **Python** con el framework **Django** y base de datos **MariaDB/MySQL**. El sistema combina funcionalidades de gestión de clientes (CRM) y un módulo especializado de control de inventario y movimientos de "Lonas".

---

## 🚀 Características Principales

### 👥 Gestión de Usuarios y Autenticación
- **Registro y Login:** Sistema de acceso seguro para usuarios.
- **Perfiles:** Gestión de perfil de usuario.
- **Gestión de Cuentas:** CRUD (Crear, Leer, Actualizar, Borrar) de usuarios registrados en el sistema.

### 📇 Módulo CRM (Customer Relationship Management)
- Registro completo de clientes.
- Control de datos de contacto: Nombre, Apellido, Email, Teléfono.
- Datos de ubicación: Dirección, Ciudad, Estado, Código Postal.
- Interfaz para añadir, visualizar, modificar y eliminar cada registro (CRUD).

### 📦 Módulo de Inventario (Historial de Lonas)
- Control de inventario y trazabilidad de materiales (Lonas).
- Registro de transacciones con los siguientes tipos de acciones:
  - 📥 **Ingreso:** Entrada de nuevo material.
  - 📤 **Descuento:** Consumo de material por orden.
  - 🔧 **Ajuste Manual:** Correcciones de inventario.
  - ❌ **Agotado:** Declaración de material sin stock.
- Cálculo automático de la **Cantidad de Cambio** (+ o -) y el **Saldo Restante** en bodega.
- Trazabilidad por ID de Orden, Talla, Notas y Usuario que realizó el movimiento.

---

## 🛠️ Tecnologías y Requisitos

- **Python:** 3.10 o superior.
- **Framework:** Django 4.2.11 LTS.
- **Base de Datos:** MariaDB / MySQL (mediante XAMPP o servidor local).
- **Controlador DB:** `PyMySQL` (integrado internamente en lugar de `mariadb` para evitar errores de compilación de C++ en Windows).
- **Entorno Virtual:** Soporte para `venv` (Recomendado usar `myenv` configurado localmente).

---

## ⚙️ Instalación y Configuración

Sigue estos pasos para configurar el proyecto en tu máquina local por primera vez.

### 1. Clonar o Ubicar el Proyecto
Asegúrate de que el proyecto esté ubicado en tu entorno local (ej. `C:\xampp\htdocs\ProyectoDjviernes`).

### 2. Configurar la Base de Datos
- Abre XAMPP y enciende los módulos de **Apache** y **MySQL**.
- Crea una base de datos en phpMyAdmin llamada `proyecto-viernes` (o importa el archivo `ecommerce (10).sql` si se provee como volcado inicial).

### 3. Activar el Entorno Virtual
Abre una terminal (PowerShell) en la raíz del proyecto y ejecuta:
```powershell
.\myenv\Scripts\Activate.ps1
```
*(Si usas un entorno diferente, reemplaza `myenv` por el nombre de tu carpeta).*

### 4. Instalar Dependencias
Una vez activado el entorno, instala los paquetes necesarios:
```powershell
pip install -r requirements.txt
pip install pymysql
```

### 5. Migraciones
Aplica las estructuras de la base de datos:
```powershell
cd dcrm
python manage.py makemigrations
python manage.py migrate
```

### 6. Iniciar el Servidor de Desarrollo
```powershell
python manage.py runserver
```

¡Listo! El proyecto debería estar corriendo en `http://127.0.0.1:8000/`.

---

## 📁 Estructura del Proyecto

```text
ProyectoDjviernes/
├── dcrm/                   # Carpeta principal de configuraciones de Django
│   ├── dcrm/               # Configuraciones (settings.py, urls.py, __init__.py con parche PyMySQL)
│   ├── website/            # App principal del proyecto (Modelos, Vistas, Templates)
│   └── manage.py           # Script principal de Django
├── myenv/                  # Entorno virtual con las dependencias
├── README.md               # Este archivo
└── requirements.txt        # Lista de dependencias de Python
```

---

## 🛡️ Seguridad
El archivo `settings.py` cuenta con directivas de seguridad listas para producción (Cookies seguras, CSRF, HSTS, prevención de clickjacking, etc.). **Nota:** Si pasas el proyecto a producción, recuerda cambiar `DEBUG = True` a `DEBUG = False`.

---
*Documentación generada automáticamente basada en el análisis del código fuente del proyecto.*
