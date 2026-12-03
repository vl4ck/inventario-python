import almacen

def main():
    productos = almacen.cargar()
    while True:
        opcion = int(input("""
----------MENÚ----------
1)Listar Productos
2)Salir
Ingrese una opción: """))
        if opcion == 1:
            if productos:
                for producto in productos:
                    print(producto)
            else:
                print('No hay productos registrados')
        elif opcion == 2:
            break
        else:
            print('En construcción......')




if __name__ == "__main__":
    main()
    