# 📝 Bitácora de Trabajo 2: UI, Formularios y Autenticación

**Fecha de Inicio:** Hace 4 días
**Fase del Proyecto:** Frontend Backend (Views & Templates)

### 🎯 Objetivos de la Sesión
- Habilitar el registro e inicio de sesión de usuarios.
- Proveer una interfaz visual unificada con plantillas heredadas.
- Permitir la visualización y edición de clientes.

### 🛠️ Tareas Realizadas
1. **Sistema de Plantillas:** Creación del archivo `base.html` con librerías Bootstrap y hojas de estilo CSS.
2. **Navegación:** Desarrollo de `navbar.html` dinámico, detectando usuarios autenticados.
3. **Formularios (forms.py):**
   - Implementación de `UserRegisterForm` extendiendo de `UserCreationForm`.
   - Implementación de `RecordForm` vinculándolo al modelo `Record`.
4. **Vistas Principales:** Programación de funciones en `views.py` para registro (`register_user`), inicio de sesión y listado de registros en la ruta home.
5. **Vistas de CRUD:** Se crearon las plantillas `add_record.html`, `update_record.html` y la página detallada `record.html`.

### ⚠️ Problemas Encontrados y Soluciones
- **Problema:** Los menús de navegación no cambiaban automáticamente según si el usuario estaba logueado.
- **Solución:** Se introdujo la variable de contexto de plantilla `{% if user.is_authenticated %}` en el navbar.

### ✅ Próximos Pasos
- Implementar el nuevo requerimiento: Módulo de control de inventario de Lonas.
