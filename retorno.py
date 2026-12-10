import json

# abrimos el archivo json
with open("peliculas.json", "r", encoding="utf-8") as archivo:
    peliculas = json.load(archivo)

def mostrar_peliculas(lista: list[dict]):
    if not lista:
        print("no se encontraron peliculas")
        return

    return [
      {
          "id": pelicula["id".lower()],
          "titulo": pelicula["titulo".lower()],
          "director": pelicula["director".lower()],
          "genero": pelicula["genero".lower()],
          "duracion": pelicula["duracion".lower()],
          "vista": pelicula["vista".lower()],
      }
      for pelicula in lista
  ]


def buscar_por_director(peliculas: list[dict], director: str) -> list[dict]:
    texto = director.lower()
    return [p for p in peliculas if texto in p["director"].lower()]


def buscar_por_titulo(peliculas: list[dict], titulo: str) -> list[dict]:
  texto = titulo.lower()
  return [p for p in peliculas if texto in p["titulo"].lower()]


def buscar_por_genero(peliculas: list[dict], genero: str) -> list[dict]:
  texto = genero.lower()
  return [p for p in peliculas if texto in p["genero"].lower()]


def filtrar_vistas(peliculas: list[dict], vista: bool) -> list[dict]: #se filtra por vista(true o false)
  return [p for p in peliculas if p["vista"] is vista] #si el campo vista coincide con true o false la muestra 


def cambiar_estado_vista(
    peliculas: list[dict], id_pelicula: int, vista: bool) -> dict | None: #se permite cambiar el estado de vista a true o false 
  for pelicula in peliculas:
    if pelicula["id"] == id_pelicula:
      pelicula["vista"] = vista
      return pelicula
  return None   #no fue usada