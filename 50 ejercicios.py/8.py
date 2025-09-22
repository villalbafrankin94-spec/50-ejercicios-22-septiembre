class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def aplicar_descuento(self, porcentaje):
        self.precio *= (1 - porcentaje / 100)

prod = Producto('001', 'Camiseta', 20.0, 50)
prod.aplicar_descuento(10)
print(f"Producto: {prod.nombre}, Precio con descuento: {prod.precio}")