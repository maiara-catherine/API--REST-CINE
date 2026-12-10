
import json

# abrimos el archivo json
with open("peliculas.json", "r", encoding="utf-8") as archivo:
    peliculas = json.load(archivo)


# funcion para mostrar peliculas
def mostrar_peliculas(lista):
    if not lista:
        print("no se encontraron peliculas")
        return

    for pelicula in lista:
        print("-------------------------")
        print("ID:", pelicula["id"])
        print("titulo:", pelicula["titulo"])
        print("director:", pelicula["director"])
        print("genero:", pelicula["genero"])
        print("duracion:", pelicula["duracion"])
        print("vista:", pelicula["vista"])


# menu principal
while True:
    print("\n===== BASE DE DATOS DE PELICULAS =====")
    print("1. mostrar todas las peliculas")
    print("2. buscar por titulo")
    print("3. buscar por genero")
    print("4. buscar por director")
    print("5. mostrar peliculas vistas")
    print("6. mostrar peliculas pendientes")
    print("0. salir")

    opcion = input("\nelegi una opcion: ")

    if opcion == "1":
        mostrar_peliculas(peliculas)

    elif opcion == "2":
        titulo = input("ingresa el titulo: ").lower()

        resultados = [
            p for p in peliculas
            if titulo in p["titulo"].lower()   #se realiza la iteración y agregación en el mismo paso
        ]

        mostrar_peliculas(resultados)

    elif opcion == "3":
        genero = input("ingresa el genero: ").lower()

        resultados = [
            p for p in peliculas
            if genero in p["genero"].lower()
        ]

        mostrar_peliculas(resultados)

    elif opcion == "4":
        director = input("ingresa el director: ").lower()

        resultados = [
            p for p in peliculas
            if director in p["director"].lower()
        ]

        mostrar_peliculas(resultados)

    elif opcion == "5":
        resultados = [
            p for p in peliculas if p["vista"] == True
        ]

        mostrar_peliculas(resultados)

    elif opcion == "6":
        resultados = [
            p for p in peliculas if p["vista"] == False
        ]

        mostrar_peliculas(resultados)

    elif opcion == "0":
        print("saliendo del programa")
        break

    else:
        print("opcion incorrecta, intenta nuevamente")

   


