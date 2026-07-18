# DICCIONARIOS

prendas = {
    "S001": ["Polera Basica", "polera", "M", "negro", "algodon", True],
    "S002": ["Jeans Slim", "pantalon", "L", "azul", "denim", False],
    "S003": ["Chaqueta Urban", "chaqueta", "M", "gris", "poliester", True],
    "S004": ["Vestido Sol", "vestido", "S", "rojo", "lino", False],
    "S005": ["Poleron Cozy", "poleron", "XL", "verde", "algodon", True],
    "S006": ["Camisa Formal", "camisa", "M", "blanco", "algodon", False]
}

bodega = {
    "S001": [7990, 12],
    "S002": [19990, 0],
    "S003": [29990, 3],
    "S004": [24990, 6],
    "S005": [17990, 8],
    "S006": [14990, 2]
}

# FUNCIONES DE VALIDACIÓN

def validar_codigo(codigo):
    codigo = codigo.strip().upper()

    if codigo == "":
        return False

    if codigo in prendas or codigo in bodega:
        return False

    return True


def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_categoria(categoria):
    return categoria.strip() != ""


def validar_talla(talla):
    return talla.strip() != ""


def validar_color(color):
    return color.strip() != ""


def validar_material(material):
    return material.strip() != ""


def validar_unisex(unisex):
    unisex = unisex.strip().lower()
    return unisex == "s" or unisex == "n"


def validar_precio(precio):
    return precio > 0


def validar_unidades(unidades):
    return unidades >= 0


# FUNCIONES DEL SISTEMA

def unidades_categoria(categoria):
    total = 0
    categoria = categoria.strip().lower()

    for codigo in prendas:
        if prendas[codigo][1].lower() == categoria:
            total += bodega[codigo][1]

    print("El total de unidades disponibles es:", total)


def busqueda_precio(p_min, p_max):
    lista_prendas = []

    for codigo in bodega:
        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]

        if p_min <= precio <= p_max and unidades != 0:
            nombre = prendas[codigo][0]
            lista_prendas.append(nombre + "--" + codigo)

    lista_prendas.sort()

    if len(lista_prendas) == 0:
        print("No hay prendas en ese rango de precios.")
    else:
        print("Las prendas encontradas son:", lista_prendas)


def actualizar_precio(codigo, nuevo_precio):
    codigo = codigo.strip().upper()

    if codigo in bodega:
        bodega[codigo][0] = nuevo_precio
        return True

    return False


def agregar_prenda(codigo, nombre, categoria, talla, color,
                   material, es_unisex, precio, unidades):
    codigo = codigo.strip().upper()

    if codigo in prendas or codigo in bodega:
        return False

    prendas[codigo] = [
        nombre.strip(),
        categoria.strip(),
        talla.strip(),
        color.strip(),
        material.strip(),
        es_unisex
    ]

    bodega[codigo] = [precio, unidades]

    return True


def eliminar_prenda(codigo):
    codigo = codigo.strip().upper()

    if codigo in prendas and codigo in bodega:
        del prendas[codigo]
        del bodega[codigo]
        return True

    return False


# PROGRAMA PRINCIPAL

while True:
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de prendas por rango de precio")
    print("3. Actualizar precio de prenda")
    print("4. Agregar prenda")
    print("5. Eliminar prenda")
    print("6. Salir")
    print("=====================================")

    try:
        opcion = int(input("Ingrese opción: "))
    except ValueError:
        print("Debe seleccionar una opción válida")
        continue

    if opcion == 1:
        categoria = input("Ingrese categoría a consultar: ")
        unidades_categoria(categoria)

    elif opcion == 2:
        while True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))

                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    break

                print("Rango de precios inválido")

            except ValueError:
                print("Debe ingresar valores enteros")

        busqueda_precio(p_min, p_max)

    elif opcion == 3:
        seguir = "s"

        while seguir == "s":
            codigo = input("Ingrese código de la prenda: ")

            while True:
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))

                    if nuevo_precio > 0:
                        break

                    print("El precio debe ser mayor que cero")

                except ValueError:
                    print("Debe ingresar un número entero")

            if actualizar_precio(codigo, nuevo_precio):
                print("Precio actualizado")
            else:
                print("El código no existe")

            seguir = input(
                "¿Desea actualizar otro precio (s/n)?: "
            ).strip().lower()

    elif opcion == 4:
        codigo = input("Ingrese código de la prenda: ")
        nombre = input("Ingrese nombre: ")
        categoria = input("Ingrese categoría: ")
        talla = input("Ingrese talla: ")
        color = input("Ingrese color: ")
        material = input("Ingrese material: ")
        unisex = input("¿Es unisex? (s/n): ")

        try:
            precio = int(input("Ingrese precio: "))
            unidades = int(input("Ingrese unidades: "))
        except ValueError:
            print("Precio o unidades inválidos")
            continue

        if not validar_codigo(codigo):
            print("Código inválido o ya existe")

        elif not validar_nombre(nombre):
            print("Nombre inválido")

        elif not validar_categoria(categoria):
            print("Categoría inválida")

        elif not validar_talla(talla):
            print("Talla inválida")

        elif not validar_color(color):
            print("Color inválido")

        elif not validar_material(material):
            print("Material inválido")

        elif not validar_unisex(unisex):
            print("Debe ingresar s o n")

        elif not validar_precio(precio):
            print("Precio inválido")

        elif not validar_unidades(unidades):
            print("Unidades inválidas")

        else:
            es_unisex = unisex.strip().lower() == "s"

            if agregar_prenda(
                codigo, nombre, categoria, talla, color,
                material, es_unisex, precio, unidades
            ):
                print("Prenda agregada")
            else:
                print("El código ya existe")

    elif opcion == 5:
        codigo = input("Ingrese código de la prenda: ")

        if eliminar_prenda(codigo):
            print("Prenda eliminada")
        else:
            print("El código no existe")

    elif opcion == 6:
        print("Programa finalizado.")
        break

    else:
        print("Debe seleccionar una opción válida")
