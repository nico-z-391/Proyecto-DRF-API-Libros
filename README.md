# Proyecto DRF: API Libros

API REST para gestión y almacenamiento de libros, construida con Django REST Framework.

## Tecnologías

- Python 3
- Django
- Django REST Framework
- SQLite

## Endpoints
```
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/books/` | Lista todos los libros |
| POST | `/api/books/` | Agrega un nuevo libro |
| GET | `/api/books/{id}/` | Detalle de un libro |
| PUT | `/api/books/{id}/` | Actualiza un libro |
| DELETE | `/api/books/{id}/` | Elimina un libro |
```

## Campos del modelo

- `id` — identificador único
- `titulo` — título del libro
- `descripcion` — descripción
- `autor` — autor del libro
- `fecha_agregado` — fecha en que se agregó (solo lectura)

## Instalación local

```bash
git clone https://github.com/nico-z-391/Proyecto-DRF-API-Libros
cd nombre-repo
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Aprendizajes clave

- Construcción de API REST con Django REST Framework
- Serializers y ViewSets con ModelViewSet
- Generación automática de rutas con DefaultRouter
- Manejo de permisos con AllowAny