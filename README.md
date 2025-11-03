# App de Recetas - Django

Sitio web dinámico de recetas construido con Django.

## Requisitos

### Estructura del Proyecto
*   **Navbar:** Navegación para "Inicio", "Recetas", "Contacto".
*   **Jumbotron:** En la página de inicio.
*   **Footer:** Con información de copyright.

### Páginas
*   **Inicio:** Bienvenida y lista de últimas recetas.
*   **Recetas (Detalle):** Página dinámica para cada receta (nombre, ingredientes, instrucciones, imagen).
*   **Contacto:** Formulario de contacto.

### Navegación
*   Enlaces funcionales en el Navbar.
*   Diseño responsivo (Bootstrap).

### Contenido Estático
*   Imágenes para las recetas en la carpeta de archivos estáticos.
*   CSS personalizado opcional.

### Modelos y Vistas
*   **Modelo `Receta`:**
    *   `nombre` (CharField)
    *   `ingredientes` (TextField)
    *   `instrucciones` (TextField)
    *   `imagen` (ImageField)
*   Uso de vistas genéricas para listar y detallar recetas.

### Plantillas (Templates)
*   Herencia de templates (template base con navbar y footer).
*   Uso de bucles `for` para listar recetas.
*   Uso de condicionales `if/else` para mostrar detalles de receta.

### Redirección y Errores
*   Manejo de error 404 si la receta no existe.
*   Redirección a una página de confirmación tras enviar el formulario de contacto.

### URLs
*   Uso de la etiqueta `{% url %}` en las plantillas.
