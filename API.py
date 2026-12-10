import json
import secrets
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel

app = FastAPI(title="API Catálogo de Cine")


# configura la autenticacion basica
security = HTTPBasic()


# verifica el usuario y la contraseña
def verificar_credenciales(
    credenciales: HTTPBasicCredentials = Depends(security)
):
    usuario_correcto = secrets.compare_digest(
        credenciales.username, "admin"
    )

    contrasena_correcta = secrets.compare_digest(
        credenciales.password, "cine123"
    )

    if not (usuario_correcto and contrasena_correcta):
        raise HTTPException(
            status_code=401,
            detail="usuario o contrasena incorrectos",
            headers={"WWW-Authenticate": "Basic"},
        )

    return credenciales.username

# define los datos de una pelicula nueva
class Pelicula(BaseModel):
    id: int
    titulo: str
    fecha_estreno: str
    director: str
    genero: str
    duracion: str
    vista: bool = False

from retorno import (
    
    buscar_por_director,
    buscar_por_genero,
    buscar_por_titulo,
    filtrar_vistas,
    cambiar_estado_vista
    
)

def leer_peliculas() -> list[dict]:
  with open("peliculas.json", "r", encoding="utf-8") as archivo:
    return json.load(archivo) #lectura del json reutilizable

def guardar_peliculas(peliculas: list[dict]) -> None: #esta función ayuda a guardar los cambios en mi json 
  with open("peliculas.json", "w", encoding="utf-8") as archivo:
    json.dump(peliculas, archivo, indent=4, ensure_ascii=False)


@app.get("/peliculas")
def ruta_todas():
  return leer_peliculas()


@app.get("/peliculas/titulo/{titulo}")
def ruta_por_titulo(titulo: str):
  peliculas = leer_peliculas()
  resultados = buscar_por_titulo(peliculas, titulo)
  return resultados


@app.get("/peliculas/genero/{genero}")
def ruta_por_genero(genero: str):
  peliculas = leer_peliculas()
  resultados = buscar_por_genero(peliculas, genero)
  return resultados


@app.get("/peliculas/director/{director}")
def ruta_por_director(director: str):
  peliculas = leer_peliculas()
  resultados = buscar_por_director(peliculas, director)
  return resultados


@app.get("/peliculas/vistas/")
def ruta_vistas():
  peliculas = leer_peliculas()
  resultados = filtrar_vistas(peliculas, True)
  return resultados


@app.get("/peliculas/pendientes/")
def ruta_pendientes():
  peliculas = leer_peliculas()
  resultados = filtrar_vistas(peliculas, False)
  return resultados


@app.patch("/peliculas/{id_pelicula}/vistas") #Realiza cambios en el archivo cambaindo el estado de VISTA
def marcar_vista(id_pelicula: int):
  peliculas = leer_peliculas()
  for pelicula in peliculas:
    if pelicula["id"] == id_pelicula:
      pelicula["vista"] = True
      guardar_peliculas(peliculas)
      return pelicula
  return {"mensaje": "Pelicula no encontrada"}



@app.patch("/peliculas/{id_pelicula}/pendientes")
def marcar_pendiente(id_pelicula: int):
    peliculas = leer_peliculas()
    for pelicula in peliculas:
        if pelicula["id"] == id_pelicula:
            pelicula["vista"] = False
            guardar_peliculas(peliculas)
            return pelicula
    return {"mensaje": "Pelicula no encontrada"}



# agrega una pelicula nueva
@app.post("/peliculas", status_code=201)
def agregar_pelicula(
    nueva_pelicula: Pelicula,  #recibe un objeto pelicula con sus atributos
    usuario: str = Depends(verificar_credenciales)
):

    peliculas = leer_peliculas()

    # comprueba que el id no este repetido
    for pelicula in peliculas:
        if pelicula["id"] == nueva_pelicula.id:
            raise HTTPException(
                status_code=409,
                detail="ya existe una pelicula con ese id"
            )

    # convierte los datos recibidos en un diccionario
    nueva = nueva_pelicula.model_dump()

    # agrega la pelicula a la lista
    peliculas.append(nueva)

    # guarda los cambios en el json
    guardar_peliculas(peliculas)

    return nueva



# elimina una pelicula por su id
@app.delete("/peliculas/{id_pelicula}")
def eliminar_pelicula(
    id_pelicula: int,
    usuario: str = Depends(verificar_credenciales)
):

    peliculas = leer_peliculas()

    # busca la pelicula que se quiere eliminar
    for pelicula in peliculas:
        if pelicula["id"] == id_pelicula:

            # elimina la pelicula de la lista
            peliculas.remove(pelicula)

            # guarda los cambios en el json
            guardar_peliculas(peliculas)

            return {"mensaje": "Pelicula eliminada correctamente"}

    return {"mensaje": "Pelicula no encontrada"}


