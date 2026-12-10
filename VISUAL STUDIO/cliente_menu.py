import requests

URL = "http://127.0.0.1:8000"

#Todas las operaciones separadas por funciones para seleccionar menú!!!

def mostrar_peliculas(peliculas:None):
  if not peliculas:
    print("No se encontraron películas.")
    return
  for pelicula in peliculas:
    print(pelicula["id"], "-", pelicula["titulo"])


def ver_todas():
  respuesta = requests.get(URL + "/peliculas")
  if respuesta.status_code == 200:
    print("\n--- Catálogo de películas ---")
    mostrar_peliculas(respuesta.json())
  else:
    print("Error al obtener las películas")


def buscar_por_titulo():
  titulo = input("\nIngresá el título que querés buscar: ")
  respuesta = requests.get(
      URL + "/peliculas/titulo/" + requests.utils.quote(titulo, safe="")
  )
  if respuesta.status_code == 200:
    print("\n--- Resultados por título ---")
    mostrar_peliculas(respuesta.json())
  else:
    print("Error al buscar por título")


def buscar_por_genero():
  genero = input("\nIngresá el género que querés buscar: ")
  respuesta = requests.get(
      URL + "/peliculas/genero/" + requests.utils.quote(genero, safe="")
  )
  if respuesta.status_code == 200:
    print("\n--- Resultados por género ---")
    mostrar_peliculas(respuesta.json())
  else:
    print("Error al buscar por género")


def buscar_por_director():
  director = input("\nIngresá el director que querés buscar: ")
  respuesta = requests.get(
      URL + "/peliculas/director/" + requests.utils.quote(director, safe="")
  )
  if respuesta.status_code == 200:
    print("\n--- Resultados por director ---")
    mostrar_peliculas(respuesta.json())
  else:
    print("Error al buscar por director")


def cambiar_vista():
  id_pelicula = input("\nIngresá el ID de la película: ")
  estado_vista = (
      input("¿Marcar como vista? (true / false): ").strip().lower()
  )

  if estado_vista == "true":
    ruta = f"{URL}/peliculas/{id_pelicula}/vistas"
  elif estado_vista == "false":
    ruta = f"{URL}/peliculas/{id_pelicula}/pendientes"
  else:
    print("Estado inválido. Escribí true o false.")
    return

  respuesta = requests.patch(ruta)
  if respuesta.status_code == 200:
    print("\nCambio de vista realizado:")
    print(respuesta.json())
  else:
    print("Error al cambiar el estado de vista")

def ver_vistas():
  respuesta = requests.get(URL + "/peliculas/vistas/")  # o URL + "/peliculas/vistas"
  if respuesta.status_code == 200:
    print("\n--- Películas vistas ---")
    mostrar_peliculas(respuesta.json())
  else:
    print("Error al obtener las películas vistas")


def ver_pendientes():
  respuesta = requests.get(URL + "/peliculas/pendientes/")  # o URL + "/peliculas/pendientes"
  if respuesta.status_code == 200:
    print("\n--- Películas pendientes ---")
    mostrar_peliculas(respuesta.json())
  else:
    print("Error al obtener las películas pendientes")


def pedir_credenciales(): #solicita credenciales para verificación
  usuario = input("Usuario: ")
  contrasena = input("Contraseña: ")
  return (usuario, contrasena)


def agregar_pelicula(): #creo un diccionario con los datos
  datos = {
      "id": int(input("ID: ")),
      "titulo": input("Título: "),
      "fecha_estreno": input("Fecha de estreno: "),
      "director": input("Director: "),
      "genero": input("Género: "),
      "duracion": input("Duración: "),
      "vista": False,
  }
  #envia solicitud a la API,el diccionario en json va a ser recibido como objeto PELICULA
  respuesta = requests.post(f"{URL}/peliculas", json=datos, auth=pedir_credenciales())#envio credenciales

  if respuesta.status_code == 201:
    print("Película agregada:", respuesta.json())
  else:
    print("Error al agregar:", respuesta.status_code, respuesta.text)


def eliminar_pelicula():
  id_pelicula = int(input("ID de la película a eliminar: "))

  respuesta = requests.delete(
      f"{URL}/peliculas/{id_pelicula}", auth=pedir_credenciales()
  )

  if respuesta.status_code == 200:
    print(respuesta.json())
  else:
    print("Error al eliminar:", respuesta.status_code, respuesta.text)


print("Iniciando cliente...")

while True:
  print("\n=== MENÚ DE PELÍCULAS ===")
  print("1. Ver todas las películas")
  print("2. Buscar por título")
  print("3. Buscar por género")
  print("4. Buscar por director")
  print("5. Cambiar estado de vista (true / false)")
  print("6. Ver peliculas vistas")
  print("7. Ver peliculas pendientes")
  print("8. Agregar pelicula")
  print("9. Eliminar pelicula")
  print("0. Salir")

  opcion = input("Elegí una opción: ").strip()

  if opcion == "1":
    ver_todas()
  elif opcion == "2":
    buscar_por_titulo()
  elif opcion == "3":
    buscar_por_genero()
  elif opcion == "4":
    buscar_por_director()
  elif opcion == "5":
    cambiar_vista()
  elif opcion == "6":
    ver_vistas()
  elif opcion == "7":
    ver_pendientes()
  elif opcion == "8":
    agregar_pelicula()
  elif opcion == "9":
    eliminar_pelicula()
  elif opcion == "0":
    print("Saliendo del cliente...")
    break
  else:
    print("Opción no válida, probá de nuevo.")