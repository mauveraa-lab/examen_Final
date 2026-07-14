
def mostrar_opciones():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por tipo de arreglo")
    print("2. Búsqueda de arreglos por rango de precio")
    print("3. Actualizar precio de arreglo")
    print("4. Agregar arreglo")
    print("5. Eliminar arreglo")
    print("6. Salir")
def validar_nombre(nombre):
    return len(nombre.strip()) > 0
arreglo = []
nombre = ""
def solicitar_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opción (1-6): "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Opción inválida. Por favor, ingrese un número entre 1 y 6.")
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero.")
            return -1
def validar_nombre(tipo_arreglo):
    return len(tipo_arreglo.strip()) > 0
def unidades_tipo(arreglos):
    tipo = input("Ingrese el tipo de arreglo: ")
    if not validar_nombre(tipo):
        print("Nombre de tipo de arreglo inválido.")
        return
    unidades = sum(1 for a in arreglos if a['tipo'] == tipo)
    print(f"Unidades de tipo '{tipo}': {unidades}")
def busqueda_precio(p_min, p_max):
    if p_min > p_max:
        print("El precio mínimo no puede ser mayor que el precio máximo.")
        return
    print(f"Arreglos con precio entre {p_min} y {p_max}:")
def buscar_codigo(codigo):
    if not codigo.strip():
        print("ingresa un codigo valido")
        return
def actualizar_precio(codigo, nuevo_precio):
    if not codigo.strip():
        print("Ingrese un código válido.")
        return
    if nuevo_precio < 0:
        print("El precio no puede ser negativo.")
        return
    for arreglo in arreglo:
        if arreglo['codigo'] == codigo:
            arreglo['precio'] = nuevo_precio
            print("Precio actualizado")
            return
    print("E código no existe")
def buscar_codigo(codigo):
    if not codigo.strip():
        print("El código no puede estar vacío.")
        return False
    if codigo.upper() in [codigo.upper() for codigo in arreglo]:
        print("El código ya existe. Ingrese un código único.")
        return False
    return True

def validar_tipo(tipo):
    return len(tipo.strip()) > 0

def validar_tamaño(tamaño):
    if tamaño != "S" and tamaño != "M" and tamaño != "L":
        print("Tamaño inválido. Debe ser 'S', 'M' o 'L'.")
        return False
    return True
def validar_tarjeta(tarjeta):
    if tarjeta == "s":
        return True
    elif tarjeta == "n":
        return True
    else:
        print("Opción inválida. Debe ser 's' o 'n'.")
        return False
def validar_unidades(unidades):
    if unidades <= 0:
        print("ingrese un número entero mayor o igual que 0.")
        return False
    return True
def validar_precio(precio):
    if precio < 0:
        print("El precio no puede ser negativo.")
        return False
    else:
        print("Ingrese un numero entero mayor o igual que 0.")
    return True
def validar_temporada(temporada):
    if not temporada.strip():
        print("La temporada no puede estar vacía.")
        return False
    return True
def validar_color(color):
    if not color.strip():
        print("El color no puede estar vacío.")
        return False
    return True
def agregar_arreglo(arreglos, codigo, tipo, tamaño, tarjeta, unidades, precio, temporada, color):
    if not buscar_codigo(codigo):
        return
    if not validar_tipo(tipo):
        return
    if not validar_tamaño(tamaño):
        return
    if not validar_tarjeta(tarjeta):
        return
    if not validar_unidades(unidades):
        return
    if not validar_precio(precio):
        return
    if not validar_temporada(temporada):
        return
    if not validar_color(color):
        return
    if not validar_nombre(nombre):
        return

    arreglo = {
        'codigo': codigo,
        'tipo': tipo,
        'tamaño': tamaño,
        'tarjeta': tarjeta,
        'unidades': unidades,
        'precio': precio,
        'temporada': temporada,
        'color': color,
        'nombre': nombre,
    }
    arreglos.append(arreglo)
    print("Arreglo agregado exitosamente.")
    bodega = {
    'precio': precio,
    'unidades': unidades,
    'nombre': nombre,
    }
   

def eliminar_arreglo(codigo):
    if not codigo.strip():
        print("Ingrese un código válido.")
        return
    for i, arreglo in enumerate(arreglo):
        if arreglo['codigo'] == codigo:
            del arreglo[i]
            print("Arreglo eliminado")
            return
    print("El código no existe")
    return

