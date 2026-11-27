from datetime import date
from producto import Producto
from rich import print



print(f'[bold green]Reporte de inventario - {date.today()}[/bold green]')


try:
    silla = Producto("Silla", 120, 10)
    silla.vender(3)
except ValueError as e:
    print(f'Error: {e}')
else:
    print(silla)


try:
    silla.vender(20)
except ValueError as e:
    print(f'Error: {e}')
else:
    print(silla)


try:
    silla.vender(-1)
except ValueError as e:
    print(f'Error: {e}')
else:
    print(silla)


try:
    silla.agregar_stock(5)
except ValueError as e:
    print(f'Error: {e}')
else:
    print(silla)