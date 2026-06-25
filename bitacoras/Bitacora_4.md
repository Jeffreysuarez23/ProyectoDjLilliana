# 📝 Bitácora de Trabajo 4: Implementación de Seguridad y Roles

**Fecha de Inicio:** Hace 2 días
**Fase del Proyecto:** Seguridad (Roles y Permisos)

### 🎯 Objetivos de la Sesión
- Limitar el acceso a los módulos críticos del sistema.
- Distinguir entre "Administradores" y "Usuarios Regulares".
- Habilitar una vista de perfil y gestión de usuarios.

### 🛠️ Tareas Realizadas
1. **Estructura de Roles:** Se optó por usar la bandera predeterminada `is_staff` de Django para diferenciar administradores.
2. **Restricción en el Backend (Views):** Implementación de la etiqueta decorativa `@login_required` para vistas privadas y se programó el chequeo `if not request.user.is_staff:` para bloquear las vistas de edición/borrado.
3. **Restricción en el Frontend (Templates):** Bloques condicionales `{% if user.is_staff %}` aplicados a botones de acción y menú de navegación.
4. **Perfil de Usuario:** Creación de la plantilla `user_profile.html` con badges que indican claramente el rol.
5. **Administración de Usuarios:** Se creó la vista completa `users_list.html` y el formulario `UpdateUserForm` para poder dar privilegios a otros sin acceder al panel de Django Admin.

### ⚠️ Problemas Encontrados y Soluciones
- **Problema:** Usuarios no autorizados podían ingresar rutas directas (URL) para intentar borrar datos.
- **Solución:** La validación lógica manual en `views.py` se encarga de rebotar la conexión mandando un mensaje de advertencia y redirigiendo al home.

### ✅ Próximos Pasos
- Pulir la experiencia de usuario (UX) implementando Single-Page Application (SPA) y validaciones vía expresiones regulares (Regex).
