# Proyecto ERP Biblioteca con Odoo y Docker

Este proyecto es una implementación mínima de un sistema ERP para la gestión de una biblioteca, desarrollado sobre Odoo y desplegado mediante Docker. Incluye un módulo personalizado para la gestión de libros.

## Tecnologías utilizadas
- **Odoo 17**: Framework ERP de código abierto.
- **Docker**: Contenedores para facilitar la instalación y despliegue.
- **PostgreSQL**: Base de datos utilizada por Odoo.
- **Python**: Para el desarrollo de módulos personalizados.

## Estructura del repositorio
```
addons/
  biblioteca/        # Módulo personalizado para la gestión de libros
    models/          # Modelos de datos (libro.py)
    views/           # Vistas XML para Odoo
    __manifest__.py  # Manifest del módulo
    __init__.py      # Inicialización del módulo
odoo-data/           # Datos y archivos internos de Odoo (ignorado en git)
db-data/             # Datos de la base de datos PostgreSQL (ignorado en git)
docker-compose.yml   # Configuración de los servicios Docker
```

## Requisitos previos
- Docker y Docker Compose instalados
- Git

## Cómo arrancar el proyecto
1. Clona el repositorio:
   ```sh
git clone https://github.com/<tu-usuario>/<tu-repo>.git
cd <tu-repo>
   ```
2. Levanta los servicios con Docker Compose:
   ```sh
docker-compose up -d
   ```
3. Accede a Odoo desde tu navegador en `http://localhost:8069`
4. Instala el módulo "Biblioteca" desde la interfaz de Odoo

## Personalización y desarrollo
- Los módulos personalizados se encuentran en `addons/biblioteca/`
- Para crear nuevos modelos, añade archivos Python en la carpeta `models/` y actualiza las vistas en `views/`
- Reinicia el contenedor de Odoo tras realizar cambios en los módulos para que se apliquen.

## Notas importantes
- Los datos de la base de datos y archivos internos están excluidos del repositorio por seguridad y tamaño.
- El archivo `.gitignore` está configurado para evitar subir datos sensibles o generados.

## Autor
- alvaro-fullstack

---
¡Gracias por revisar este proyecto! Si tienes dudas o sugerencias, puedes abrir un issue o contactar al autor.
