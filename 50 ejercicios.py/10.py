class Contacto:
    def __init__(self, nombre, telefono, email):
        self.nombre = nombre
        self.telefono = telefono
        self.email = email

class Agenda:
    def __init__(self):
        self.contactos = []

    def agregar(self, contacto):
        self.contactos.append(contacto)

    def buscar_por_nombre(self, nombre):
        return [c for c in self.contactos if c.nombre.lower() == nombre.lower()]

agenda = Agenda()
agenda.agregar(Contacto("Juan", "12345", "juan@mail.com"))
encontrados = agenda.buscar_por_nombre("Juan")
for c in encontrados:
    print(f"Nombre: {c.nombre}, Tel: {c.telefono}, Email: {c.email}")