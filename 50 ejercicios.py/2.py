class Calculadora:
    def sumar(self, a, b):
        return a + b

    def restar(self, a, b):
        return a - b

    def multiplicar(self, a, b):
        return a * b

    def dividir(self, a, b):
        if b == 0:
            return "Error: División por cero no permitida."
        return a / b

calc = Calculadora()
print(calc.sumar(5, 3))
print(calc.dividir(5, 0))