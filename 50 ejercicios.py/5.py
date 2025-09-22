class Estudiante:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.calificaciones = []

    def agregar_calificacion(self, calificacion):
        self.calificaciones.append(calificacion)

    def calcular_promedio(self):
        if self.calificaciones:
            return sum(self.calificaciones) / len(self.calificaciones)
        return 0

est = Estudiante("Ana", 20)
est.agregar_calificacion(8)
est.agregar_calificacion(9)
print(f"Promedio: {est.calcular_promedio()}")