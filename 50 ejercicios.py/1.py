class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def presentarse(self):
        return f"Hola, soy {self.nombre}, un {self.especie} de {self.edad} años."

# Instancias
mascota1 = Mascota("Rex", "perro", 5)
mascota2 = Mascota("Mimi", "gato", 3)
mascota3 = Mascota("Nemo", "pez", 1)

print(mascota1.presentarse())
print(mascota2.presentarse())
print(mascota3.presentarse())