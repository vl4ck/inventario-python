
class Producto():
    def __init__(self, nombre, precio, stock):
        if precio <= 0:
            raise ValueError('Precio inválido')
        if stock < 0:
            raise ValueError('Stock inválido')
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def __str__(self):
        return f'{self.nombre} | S/{self.precio} | Stock: {self.stock}'

    def agregar_stock(self, cantidad):
        if cantidad <=0:
            raise ValueError('La cantidad debe ser positiva y diferente de 0')
        self.stock += cantidad

    def vender(self, cantidad):

        if self.stock == 0:
            raise ValueError('No hay stock')
        elif cantidad <= 0:
            raise ValueError('La cantidad debe ser positiva')
        elif cantidad > self.stock:
            raise ValueError('Stock insuficiente')
        self.stock -= cantidad


if __name__ == "__main__":
    mesa = Producto("Mesa", 250, 10)
    mesa.agregar_stock(5)
    print(mesa.stock)  
    print(mesa)  # 15

    silla = Producto("Silla", 120, 10)
    silla.vender(3)
    print(silla)
    silla.agregar_stock(5)
    print(silla)
    silla.vender(12)
    print(silla)
    silla.vender(5)