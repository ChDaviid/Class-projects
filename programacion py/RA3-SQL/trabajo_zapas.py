import psycopg2

conexion = psycopg2.connect(
    host="localhost",
    port=5432,
    dbname="zapatillas",
    user="postgres",
    password = "curso",
    connect_timeout=5
)

print("Conexión establecida correctamente con zapatillas")


# Una función para cargar cada tabla en una lista.
cur = conexion.cursor()

def cargar_tabla(nombre):
    cur.execute("SELECT * FROM " + nombre)
    return cur.fetchall()

marcas = cargar_tabla("marca.marcas")
categorias = cargar_tabla("modelo.categorias")
colores = cargar_tabla("modelo.colores")
modelos = cargar_tabla("modelo.modelos")
variantes = cargar_tabla("modelo.variantes")
tallas = cargar_tabla("stock.tallas")
inventario = cargar_tabla("stock.inventario")

cur.close()

conexion.close()



#Menu

#Ver modelos de zapatillas
def ver_modelos():
    print("Modelos:")
    for modelo in modelos:
        print(modelo[3])

#Ver marcas de zapatillas
def ver_marcas():
    print("Marcas:")
    for marca in marcas:
        print(marca[1])


#Ver modelos de una marca
def ver_modelos_marca():
    ver_marcas()
    print("---------------")
    nombre = input("Escribe una marca: ").strip().lower()
    print("---------------")
    encontrada = False

    for marca in marcas:
        if marca[1].lower() == nombre:
            encontrada = True
            print("Modelos disponibles:")

            for modelo in modelos:
                if modelo[1] == marca[0]:
                    print(modelo[3])

    if encontrada == False:
        print("Esa marca no existe")


#Buscar por precio
def buscar_por_precio():
    try:
        precio_max = float(input("Introduce el precio máximo: "))
    except ValueError:
        print("Por favor, intruduzca un número válido.")
        return
    if precio_max < 0:
        print("El precio no puede ser negativo.")
        return
    encontrado = False
    for modelo in modelos:
        if modelo[4] <= precio_max:
            print(f"Modelo: {modelo[3]}, Precio: {modelo[4]} €")
            encontrado = True

    if encontrado == False:
        print("No hay modelos disponibles por debajo de ese precio.")



#Ver tallas y colores de un modelo
def ver_tallas_colores():
    ver_modelos()
    print("---------------")
    nombre = input("Introduce el nombre del modelo: ").strip().lower()
    print("---------------")
    modelo_encontrado = None
    for modelo in modelos:
        if modelo[3].lower() == nombre:
            modelo_encontrado = modelo

    if modelo_encontrado is None:
        print("Ese modelo no existe.")
        return

    disponible = False
    for variante in variantes:
        if variante[1] == modelo_encontrado[0]:
            for color in colores:
                if color[0] == variante[2]:
                    nombre_color = color[1]
                    for producto in inventario:
                        if producto[1] == variante[0] and producto[4] > 0:
                            for talla in tallas:
                                if talla[0] == producto[2]:
                                    print("Color: ", nombre_color, ", Talla: ", talla[1])
                                    disponible = True
    if disponible == False:
        print("Este modelo no tiene stock disponible.")                                


def consultar_precio_stock():
    ver_modelos()
    print("---------------")
    nombre = input("Introduce el nombre del modelo: ").strip().lower()
    modelo_encontrado = None
    for modelo in modelos:
        if modelo[3].lower() == nombre:
            modelo_encontrado = modelo

    if modelo_encontrado is None:
        print("Ese modelo no existe.")
        return
    total = 0
    for variante in variantes:
        if variante[1] == modelo_encontrado[0]:
            for producto in inventario:
                if producto[1] == variante[0]:
                    total = total + producto[4]

    print("Modelo: ", modelo_encontrado[3])
    print("Precio: ", modelo_encontrado[4], "€")
    print("Stock disponible: ", total)



def salir():
    print("Saliendo del programa...")
    exit()



while True:
    print("\n--- Menú ---")
    print("1. Ver marcas de zapatillas")
    print("2. Ver modelos de una marca")
    print("3. Buscar por precio")
    print("4. Ver tallas y colores de un modelo")
    print("5. Consultar precio y stock de un modelo")
    print("6. Salir")

    opcion = input("Selecciona una opción (1-6): ")

    if opcion == "1":
        print("---------------")
        ver_marcas()
        print("---------------")
    elif opcion == "2":
        print("---------------")
        ver_modelos_marca()
        print("---------------")
    elif opcion == "3":
        print("---------------")
        buscar_por_precio()
        print("---------------")
    elif opcion == "4":
        print("---------------")
        ver_tallas_colores()
        print("---------------")
    elif opcion == "5":
        print("---------------")
        consultar_precio_stock()
        print("---------------")
    elif opcion == "6":
        print("---------------")
        salir()
        print("---------------")
    else:
        print("Opción no válida. Por favor, selecciona una opción del 1 al 6.")