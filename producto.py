
class Producto():
    def __init__(self, nombre, precio, stock):
        if nombre.strip() == "":
            raise ValueError('Nombre inválido')
        if precio <= 0:
            raise ValueError('Precio inválido')
        if stock < 0:
            raise ValueError('Stock inválido')
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def __str__(self):
        return f'{self.nombre} | S/ {self.precio} | Stock: {self.stock}'

    def agregar_stock(self, cantidad):
        if cantidad <=0:
            raise ValueError('La cantidad debe ser positiva y diferente de 0')
        self.stock += cantidad

    def vender(self, cantidad):
        if cantidad <= 0:
            raise ValueError('La cantidad debe ser positiva')
        elif cantidad > self.stock:
            raise ValueError('Stock insuficiente')
        self.stock -= cantidad

    def to_dict(self):
        return {"nombre": self.nombre, "precio": self.precio, "stock": self.stock}

    def valor_total(self):
        return self.stock * self.precio

if __name__ == "__main__":
    mesa = Producto("Mesa", 250, 10)
    mesa.agregar_stock(5)
    print(mesa.stock)  
    print(mesa)
    print(mesa.to_dict())
    print(mesa.valor_total())

