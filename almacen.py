from producto import Producto
import json

def guardar(productos):
    lista = []
    for producto in productos:
        lista.append(producto.to_dict())
    with open("inventario.json", "w", encoding="utf-8") as archivo:
        json.dump(lista, archivo, indent=4, ensure_ascii=False)

def cargar():
    try:
        with open("inventario.json", "r", encoding="utf-8") as archivo:
            lista = json.load(archivo)
    except FileNotFoundError:
        return []

    productos = []

    for p in lista:
        nuevo_producto = Producto(p["nombre"], p["precio"], p["stock"])
        productos.append(nuevo_producto)
    return productos

def buscar_producto(productos, nombre):
    for p in productos:
        if p.nombre.lower() == nombre.lower():
            return p
    return None


def agregar_producto(productos, producto):
    if buscar_producto(productos, producto.nombre) is not None:
        raise ValueError(f'Ya existe un producto llamado {producto.nombre}')
    productos.append(producto)
        


if __name__ == "__main__":
    productos = cargar()
    print(f'Productos cargados: {len(productos)}')
    try:
        agregar_producto(productos,Producto('Escritorio', 120, 10))

    except ValueError as e:
        print(f'Error: {e}')
    else:
        guardar(productos)

    try:
        agregar_producto(productos,Producto('Silla', 50, 5))
    
    except ValueError as e:
        print(f'Error: {e}')
    else:
        guardar(productos)
    
        

    for producto in productos:
        print(producto)