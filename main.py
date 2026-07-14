import variable as var
arreglo = []
bodega = []
def main():
    while True:
        var.mostrar_opciones()
        opcion = var.solicitar_opcion()
        if opcion == 1:
            var.unidades_tipo(arreglo)
            
        elif opcion == 2:
            try:
                p_min = float(input("Ingrese el precio mínimo: "))
                p_max = float(input("Ingrese el precio máximo: "))
                var.busqueda_precio(p_min, p_max)
                print(f"los arreglos encontrados son: [{var.buscar_codigo(bodega, arreglo)}]")
            except ValueError:
                print("Debe ingreasar valores enteros.")
            continue
        
        elif opcion == 3:
            codigo = input("Ingrese el código del arreglo a actualizar: ")
            nuevo_precio = float(input("Ingrese el nuevo precio: "))
            var.actualizar_precio(codigo, nuevo_precio)
        elif opcion == 4:
            codigo = input("Ingrese el código del nuevo arreglo: ")
            tipo = input("Ingrese el tipo del nuevo arreglo: ")
            tamaño = input("Ingrese el tamaño del nuevo arreglo (S, M, L): ")
            tarjeta = input("¿El nuevo arreglo tiene tarjeta? (s/n): ")
            unidades = int(input("Ingrese la cantidad de unidades: "))
            precio = float(input("Ingrese el precio del nuevo arreglo: "))
            temporada = input("Ingrese la temporada del nuevo arreglo: ")
            color = input("Ingrese el color del nuevo arreglo: ")
            nombre = input("Ingrese el nombre del nuevo arreglo: ")
            var.agregar_arreglo(arreglo, codigo, tipo, tamaño, tarjeta, unidades, precio, temporada, color)
        elif opcion == 5:
            codigo = input("Ingrese el código del arreglo a eliminar: ")
            var.eliminar_arreglo(codigo)
        elif opcion == 6:
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida.")
if __name__ == "__main__":
   
    main()
