import almacen
from producto import Producto

def main():
    productos = almacen.cargar()
    while True:
        opcion = input("""
    ----------MENÚ----------
    1)Listar Productos
    2)Agregar Producto
    3)Registrar Venta
    4)Reponer Stock
    5)Eliminar Producto
    6)Reporte
    0)Salir
    Ingrese una opción: """)
        if opcion == "1":
            menu_listar(productos)
        elif opcion == "2":
            menu_agregar(productos)
        elif opcion in ["3","4","5","6"]:
                print('En construcción......')
        elif opcion == "0":
            print("Saliendo de la app")
            break
        else:
            print('Opción no válida')

def menu_listar(productos):
    if productos:
        for producto in productos:
            print(producto)
    else:
        print('No hay productos registrados')

def menu_agregar(productos):
    nombre = input("Nombre: ").strip()
    try:
        precio = float(input("Precio: "))
        stock = int(input("Stock: "))
        nuevo = Producto(nombre, precio, stock)
        almacen.agregar_producto(productos, nuevo)
    except ValueError as e:
        print(f"Error: {e}")
    else:
        almacen.guardar(productos)
        print(f"Producto {nombre} agregado correctamente")
        


if __name__ == "__main__":
    main()
    