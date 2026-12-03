import csv
from getpass import getpass
from pathlib import Path

import mysql.connector




def cargar_datos():
    contrasena = getpass("Contraseña de MySQL: ")
    conexion = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
                password=contrasena,
        database="starwars",
        connection_timeout=10
    )
    cursor = conexion.cursor()
    try:
        cursor.execute("""
            SELECT Episodio.idEpisodio, Episodio.titulo,
                   Episodio.anioEstreno, Episodio.director,
                   Episodio.duracionMinutos, Personaje.nombre,
                   Personaje.especie, Personaje.planetaOrigen,
                   Personaje.afiliacion, Personaje.usaFuerza
            FROM Episodio
            INNER JOIN Personaje
                ON Episodio.idEpisodio = Personaje.idEpisodio
            ORDER BY Episodio.idEpisodio, Personaje.idPersonaje
        """)
        datos = cursor.fetchall()
    finally:
        cursor.close()
        conexion.close()
    return datos


def cargar_directores():
    directores = {}
    ruta = Path(__file__).with_name("Directores.txt")
    with open(ruta, encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo, delimiter=";")
        for fila in lector:
            directores[fila["nombre"]] = {
                "anioNacimiento": int(fila["anioNacimiento"]),
                "pais": fila["pais"],
                "otraPelicula": fila["otraPelicula"],
                "episodios": 0
            }
    return directores


# Opción 1
def mostrar_episodios(datos):
    episodios_mostrados = set()
    for fila in datos:
        if fila[0] not in episodios_mostrados:
            print(f"{fila[0]}. {fila[1]} | Año: {fila[2]} | "
                  f"Director: {fila[3]} | Duración: {fila[4]} minutos")
            episodios_mostrados.add(fila[0])


# Opción 2
def mostrar_personajes_episodio(datos):
    try:
        identificador = int(input("Identificador del episodio: "))
    except ValueError:
        print("Debes introducir un número entero.")
        return

    encontrados = 0
    for fila in datos:
        if fila[0] == identificador:
            fuerza = "Sí" if fila[9] else "No"
            planeta = fila[7] if fila[7] is not None else "Desconocido"
            print(f"{fila[5]} | Especie: {fila[6]} | Planeta: {planeta} | "
                  f"Afiliación: {fila[8]} | Usa la Fuerza: {fuerza}")
            encontrados += 1

    if encontrados == 0:
        print("El episodio no existe en los datos cargados.")
    print(f"Personajes encontrados: {encontrados}")


# Opción 3
def buscar_personajes(datos):
    texto = input("Texto que contiene el nombre: ").strip().lower()
    if texto == "":
        print("Escribe al menos un carácter.")
        return

    encontrados = 0
    for fila in datos:
        if texto in fila[5].lower():
            print(f"{fila[5]} | Especie: {fila[6]}")
            encontrados += 1

    if encontrados == 0:
        print("No hay personajes que coincidan con la búsqueda.")
    print(f"Personajes encontrados: {encontrados}")


# Opción 4
def mostrar_especies(datos):
    especies = set()
    for fila in datos:
        especies.add(fila[6])
    for especie in sorted(especies):
        print(especie)
    print(f"Especies diferentes: {len(especies)}")


# Opción 5
def mostrar_afiliaciones(datos):
    afiliaciones = set()
    for fila in datos:
        afiliaciones.add(fila[8])
    for afiliacion in sorted(afiliaciones):
        print(afiliacion)
    print(f"Afiliaciones diferentes: {len(afiliaciones)}")


# Opción 6
def mostrar_planetas(datos):
    planetas = set()
    for fila in datos:
        if fila[7] is not None:
            planetas.add(fila[7])
    for planeta in sorted(planetas):
        print(planeta)
    print(f"Planetas diferentes: {len(planetas)}")


# Opción 7
def mostrar_personajes_especie(datos):
    especie = input("Especie: ").strip().lower()
    encontrados = 0
    for fila in datos:
        if fila[6].lower() == especie:
            print(f"{fila[5]} | Afiliación: {fila[8]}")
            encontrados += 1

    if encontrados == 0:
        print("No hay personajes de esa especie.")
    print(f"Personajes encontrados: {encontrados}")


# Opción 8
def contar_fuerza(datos):
    usan_fuerza = 0
    no_usan_fuerza = 0
    for fila in datos:
        if fila[9]:
            usan_fuerza += 1
        else:
            no_usan_fuerza += 1
    print(f"Personajes que usan la Fuerza: {usan_fuerza}")
    print(f"Personajes que no usan la Fuerza: {no_usan_fuerza}")


# Opción 9
def mostrar_directores(directores):
    for nombre, informacion in directores.items():
        print(f"{nombre} | Nacimiento: {informacion['anioNacimiento']} | "
              f"País: {informacion['pais']} | "
              f"Otra película: {informacion['otraPelicula']}")


# Cálculo compartido por las opciones 10 y 11.
def calcular_episodios(datos, directores):
    for informacion in directores.values():
        informacion["episodios"] = 0

    episodios_contados = set()
    for fila in datos:
        identificador = fila[0]
        director = fila[3]
        if identificador not in episodios_contados:
            if director in directores:
                directores[director]["episodios"] += 1
            episodios_contados.add(identificador)


# Opción 10
def mostrar_numero_episodios(datos, directores):
    calcular_episodios(datos, directores)
    for nombre, informacion in directores.items():
        print(f"{nombre}: {informacion['episodios']} episodios")


# Opción 11
def mostrar_directores_maximo(datos, directores):
    if not directores:
        print("No hay directores cargados.")
        return

    calcular_episodios(datos, directores)
    maximo = 0
    for informacion in directores.values():
        if informacion["episodios"] > maximo:
            maximo = informacion["episodios"]

    for nombre, informacion in directores.items():
        if informacion["episodios"] == maximo:
            print(f"{nombre}: {maximo} episodios")


# Opción 12
def mostrar_informacion_director(datos, directores):
    busqueda = input("Nombre del director: ").strip().lower()
    nombre_encontrado = ""
    for nombre in directores:
        if nombre.lower() == busqueda:
            nombre_encontrado = nombre
            break

    if nombre_encontrado == "":
        print("El director no existe.")
        return

    informacion = directores[nombre_encontrado]
    print(f"Director: {nombre_encontrado}")
    print(f"Año de nacimiento: {informacion['anioNacimiento']}")
    print(f"País: {informacion['pais']}")
    print(f"Otra película: {informacion['otraPelicula']}")

    episodios_mostrados = set()
    for fila in datos:
        if fila[3] == nombre_encontrado:
            if fila[0] not in episodios_mostrados:
                print(f"{fila[1]} | Año: {fila[2]}")
                episodios_mostrados.add(fila[0])
    print(f"Episodios dirigidos: {len(episodios_mostrados)}")


def mostrar_menu():
    print("""
ARCHIVO GALÁCTICO

1. Mostrar los episodios.
2. Mostrar los personajes de un episodio.
3. Buscar personajes por su nombre.
4. Mostrar las especies sin duplicados.
5. Mostrar las afiliaciones sin duplicados.
6. Mostrar los planetas de origen sin duplicados.
7. Mostrar los personajes de una especie.
8. Contar los personajes que usan la Fuerza y los que no.
9. Mostrar la información de los directores.
10. Calcular y mostrar el número de episodios de cada director.
11. Mostrar los directores que más episodios han dirigido.
12. Mostrar los episodios y la información de un director.
0. Salir.
""")


def main():
    try:
        datos = cargar_datos()
        directores = cargar_directores()
    except mysql.connector.Error as error:
        print(f"No se pudieron cargar los datos de MySQL: {error}")
        return
    except (OSError, UnicodeError, KeyError, ValueError, csv.Error) as error:
        print(f"No se pudo cargar Directores.txt: {error}")
        return

    print(f"Datos cargados: {len(datos)} filas y {len(directores)} directores.")
    opcion = ""
    while opcion != "0":
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()
        print()
        if opcion == "1":
            mostrar_episodios(datos)
        elif opcion == "2":
            mostrar_personajes_episodio(datos)
        elif opcion == "3":
            buscar_personajes(datos)
        elif opcion == "4":
            mostrar_especies(datos)
        elif opcion == "5":
            mostrar_afiliaciones(datos)
        elif opcion == "6":
            mostrar_planetas(datos)
        elif opcion == "7":
            mostrar_personajes_especie(datos)
        elif opcion == "8":
            contar_fuerza(datos)
        elif opcion == "9":
            mostrar_directores(directores)
        elif opcion == "10":
            mostrar_numero_episodios(datos, directores)
        elif opcion == "11":
            mostrar_directores_maximo(datos, directores)
        elif opcion == "12":
            mostrar_informacion_director(datos, directores)
        elif opcion == "0":
            print("Hasta luego.")
        else:
            print("Opción no válida. Vuelve a intentarlo.")


if __name__ == "__main__":
    main()

