
import requests

print("iniciando cliente")

url = "http://127.0.0.1:8000"

# consulta todas las peliculas
respuesta = requests.get(url + "/peliculas")

print("url consultada:", respuesta.url)
print("codigo de respuesta:", respuesta.status_code)

if respuesta.status_code == 200: #corrobora operación exitosa

    peliculas = respuesta.json()

    print("\ncatalogo de peliculas")

    for pelicula in peliculas:
        print(pelicula["id"], "-", pelicula["titulo"])

    # permite buscar una pelicula por titulo
    titulo = input("\ningresa el titulo que queres buscar: ")

    respuesta_busqueda = requests.get(
        url + "/peliculas/titulo/" + requests.utils.quote(titulo, safe="")
    )

    if respuesta_busqueda.status_code == 200:

        resultados = respuesta_busqueda.json()

        print("\nresultados por titulo")

        if resultados:
            for pelicula in resultados:
                print(pelicula["id"], "-", pelicula["titulo"])
        else:
            print("no se encontraron peliculas")

    else:
        print("error al buscar por titulo")

    #permite buscar por genero
    genero = input("\ningresa el genero que queres buscar: ")

    respuesta_genero = requests.get(
        url + "/peliculas/genero/" + requests.utils.quote(genero, safe="")
    )

    if respuesta_genero.status_code == 200:

        resultados_genero = respuesta_genero.json()

        print("\nresultados por genero")

        if resultados_genero:
            for pelicula in resultados_genero:
                print(pelicula["id"], "-", pelicula["titulo"])
        else:
            print("no se encontraron peliculas")

    else:
        print("error al buscar por genero")

    # permite buscar peliculas por director
    director = input("\ningresa el director que queres buscar: ")

    respuesta_director = requests.get(
        url + "/peliculas/director/" + requests.utils.quote(director, safe="")
    )

    if respuesta_director.status_code == 200:

        resultados_director = respuesta_director.json()

        print("\nresultados por director")

        if resultados_director:
            for pelicula in resultados_director:
                print(pelicula["id"], "-", pelicula["titulo"])
        else:
            print("no se encontraron peliculas")

    else:
        print("error al buscar por director")

    #cambiar estado d evista a true/false
    id_pelicula = input("\ningresa el id de la pelicula para cambiar vista: ")
    estado_vista = (
      input("marcar como vista? (true / false): ").strip().lower()
  )

    if estado_vista == "true":
      respuesta_vista = requests.patch(url + "/peliculas/" + id_pelicula + "/vista")
    elif estado_vista == "false":
      respuesta_vista = requests.patch(
        url + "/peliculas/" + id_pelicula + "/pendiente"
    )
    else:
     respuesta_vista = None
    print("estado invalido, ingresa true o false")

    if respuesta_vista is not None:
     if respuesta_vista.status_code == 200:
      print("\ncambio de vista realizado:")
      print(respuesta_vista.json())
     else:
      print("error al cambiar el estado de vista")
