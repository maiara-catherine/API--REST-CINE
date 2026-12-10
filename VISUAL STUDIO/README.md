# API REST para Gestión de Películas

Aplicación cliente-servidor en Python para consultar, filtrar y administrar un catálogo de películas mediante peticiones HTTP sobre red local y persistencia en JSON.

**Autora:** Maiara Aranda

## Entorno y arquitectura

* **Servidor:** Python 3, FastAPI, Uvicorn y Pydantic. Escucha peticiones HTTP (`GET`, `POST`, `PATCH`, `DELETE`) y lee/escribe el catálogo en disco.
* **Cliente:** Python 3, aplicación interactiva de consola (`cliente_menu.py`) con `requests`, configuración de `URL` (`http://<IP_SERVIDOR>:8000`) y autenticación HTTP Basic (`auth`) en operaciones protegidas.
* **Persistencia:** `peliculas.json` (UTF-8), arreglo de 30 objetos validados por el modelo `Pelicula`.

## Componentes

* `API.py`: instancia de FastAPI, endpoints REST, modelo `Pelicula`, seguridad `HTTPBasic` y funciones `leer_peliculas()` y `guardar_peliculas()`.
* `retorno.py`: funciones de negocio y filtrado (`buscar_por_titulo`, `buscar_por_genero`, `buscar_por_director`, `filtrar_vistas`, `cambiar_estado_vista`).
* `peliculas.json`: catálogo almacenado localmente.
* `cliente_menu.py`: menú interactivo de consola.

## Modelo de datos (`Pelicula`)

| Propiedad | Tipo | Por defecto | Descripción |
| :--- | :--- | :--- | :--- |
| `id` | `int` | Obligatorio | Identificador numérico entero único |
| `titulo` | `str` | Obligatorio | Título de la película |
| `fecha estreno` | `str` | Obligatorio | Fecha o año de estreno en formato texto |
| `director` | `str` | Obligatorio | Nombre y apellido del director/a |
| `genero` | `str` | Obligatorio | Género principal |
| `duracion` | `str` | Obligatorio | Duración total como cadena |
| `vista` | `bool` | `False` | Estado de visualización (`true` vista, `false` pendiente) |

## Endpoints

| Método | Endpoint | Seguridad | Descripción / Respuestas |
| :--- | :--- | :--- | :--- |
| `GET` | `/peliculas` | Pública | Listado completo (`200 OK`) |
| `GET` | `/peliculas/titulo/{titulo}` | Pública | Filtra por título (`200 OK`) |
| `GET` | `/peliculas/genero/{genero}` | Pública | Filtra por género (`200 OK`) |
| `GET` | `/peliculas/director/{director}` | Pública | Filtra por director (`200 OK`) |
| `GET` | `/peliculas/vistas/` | Pública | Películas con `vista: true` (`200 OK`) |
| `GET` | `/peliculas/pendientes/` | Pública | Películas con `vista: false` (`200 OK`) |
| `PATCH` | `/peliculas/{id_pelicula}/vistas` | Pública | Cambia `vista` a `true` y guarda (`200 OK`) |
| `PATCH` | `/peliculas/{id_pelicula}/pendientes` | Pública | Cambia `vista` a `false` y guarda (`200 OK`) |
| `POST` | `/peliculas` | HTTP Basic | Crea película desde JSON (`201 Created`, `401`, `409`) |
| `DELETE` | `/peliculas/{id_pelicula}` | HTTP Basic | Elimina película por ID (`200 OK`, `401`) |

## Uso en red local

1. **Servidor (Host 1):** activar `venv`, consultar IPv4 con `ipconfig` y ejecutar:
   ```bash
   uvicorn API:app --host 0.0.0.0 --port 8000
