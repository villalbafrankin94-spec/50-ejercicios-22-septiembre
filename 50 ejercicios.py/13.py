class Temperatura:
    def __init__(self, valor, unidad='C'):
        self.valor = valor
        self.unidad = unidad.upper()

    def a_fahrenheit(self):
        if self.unidad == 'C':
            return self.valor * 9/5 + 32
        elif self.unidad == 'K':
            return (self.valor - 273.15) * 9/5 + 32
        return self.valor

    def a_celsius(self):
        if self.unidad == 'F':
            return (self.valor - 32) * 5/9
        elif self.unidad == 'K':
            return self.valor - 273.15
        return self.valor

    def a_kelvin(self):
        if self.unidad == 'C':
            return self.valor + 273.15
        elif self.unidad == 'F':
            return (self.valor - 32) * 5/9 + 273.15
        return self.valor
