
class Producto():
    def __init__(self, nombre, precio, stock):
        if precio <= 0:
            raise ValueError('Precio inválido')
        if stock < 0:
            raise ValueError('Stock inválido')
        self.nombre = nombre
        self.precio = precio
        self.stock = stock


    def valor_total(self):
        return self.stock * self.precio

print(__name__)
if __name__ == "__main__":
    producto_prueba = Producto('Escritorio', 1500, 20)
    print(producto_prueba.valor_total())