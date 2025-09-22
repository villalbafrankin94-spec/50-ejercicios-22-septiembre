class Libro:
    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.prestado = False

    def prestar(self):
        if not self.prestado:
            self.prestado = True
            return "Libro prestado."
        return "Ya está prestado."

    def devolver(self):
        if self.prestado:
            self.prestado = False
            return "Libro devuelto."
        return "El libro ya estaba disponible."
