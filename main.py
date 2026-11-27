from datetime import date
from producto import Producto
from rich import print

datos = [
    ("Mesa", 250, 10),
    ("Silla", -120, 15),
    ("Mouse", 80, -3),
]

print(f'[bold green]Reporte de inventario - {date.today()}[/bold green]')

for nombre, precio, stock in datos:
    try:
        producto = Producto(nombre, precio, stock)
    except ValueError as e:
        print(f'Error: {e}')
    else:
        print(producto.valor_total())
    finally:
        print('Finalizo la operación')
