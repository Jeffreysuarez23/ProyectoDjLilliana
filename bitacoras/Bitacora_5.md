# 📝 Bitácora de Trabajo 5: Validación, UX y UML

**Fecha de Inicio:** Hace 1 día
**Fase del Proyecto:** Refactorización, UX y Documentación

### 🎯 Objetivos de la Sesión
- Implementar validaciones de seguridad profunda en formularios con expresiones regulares.
- Transformar la navegación de recarga completa en navegación asíncrona SPA.
- Generar la documentación técnica del sistema en UML.

### 🛠️ Tareas Realizadas
1. **Validaciones Regex:** Implementación de expresiones regulares estrictas (Ej. Email, Teléfonos, Nombres sin caracteres extraños) en el backend a través de la librería `django.core.validators`.
2. **Frontend en Tiempo Real:** Se enlazaron las regex en el frontend manipulando atributos `data-pattern` a través de JavaScript, brindando retroalimentación de color rojo/verde en los bordes de los campos.
3. **Sistema SPA:** Creación de script de JavaScript en `base.html` que intercepta `clicks` y usa la API `Fetch` para recargar solo el contenedor principal del cuerpo de la página con animaciones de opacidad (desplazamiento).
4. **Capa de Seguridad Server:** Refactorización del archivo `settings.py` integrando las 4 capas de seguridad documentadas y uso de variables en formato correcto.
5. **Generación UML:** Diseño de 5 diagramas en estándar PlantUML (Casos de Uso, Clases, ER, Secuencia y Estados).

### ⚠️ Problemas Encontrados y Soluciones
- **Problema:** El sistema de alertas del sistema (`messages`) aparecía duplicado en ciertas plantillas.
- **Solución:** Consolidación global de las alertas en `base.html` y unificación de notificaciones en un pop-up flotante auto-cerrable a los 5 segundos vía JavaScript.

### ✅ Resultado Final
El sistema cumple estrictamente con el documento de entregables finales estipulado en la materia. Repositorio consolidado y listo para entrega.
