# 📝 Bitácora de Trabajo 3: Módulo de Inventario (Lonas)

**Fecha de Inicio:** Hace 3 días
**Fase del Proyecto:** Desarrollo de Nueva Funcionalidad (Feature)

### 🎯 Objetivos de la Sesión
- Introducir un modelo de trazabilidad para materiales específicos (Lonas).
- Registrar movimientos positivos (ingreso) y negativos (consumo) en el stock.
- Integrar la funcionalidad al panel principal.

### 🛠️ Tareas Realizadas
1. **Modelado de Datos:** Desarrollo del modelo `HistorialLona` en `models.py`.
2. **Campos Especializados:** Se establecieron elecciones (`choices`) para la columna Acción (Ingreso, Descuento, Agotado, Ajuste manual).
3. **Relación de Entidades:** Se agregó una clave foránea (`ForeignKey`) vinculando cada movimiento con el Usuario (`auth_user`) que realiza el cambio.
4. **Formularios de Inventario:** Creación de `HistorialLonaForm`.
5. **Vistas CRUD:** Desarrollo completo de lógica para listar (`historial_lonas.html`), crear, ver detalles y eliminar un movimiento de lona.

### ⚠️ Problemas Encontrados y Soluciones
- **Problema:** En el historial visual era difícil distinguir entre entradas y salidas.
- **Solución:** Se aplicó formato condicional y "badges" de colores en las plantillas HTML dependiendo del valor numérico de la cantidad de cambio y de la acción realizada.

### ✅ Próximos Pasos
- Endurecer la seguridad del sistema controlando qué usuarios pueden editar datos (RBAC).
