class ContadorTexto:
    def __init__(self, texto):
        self.texto = texto

    def contar_palabras(self):
        return len(self.texto.split())

    def contar_caracteres(self):
        return len(self.texto)

    def contar_lineas(self):
        return len(self.texto.splitlines())

texto_demo = """Hola mundo
Esta es una prueba."""

contador = ContadorTexto(texto_demo)
print(f"Palabras: {contador.contar_palabras()}, Caracteres: {contador.contar_caracteres()}, Líneas: {contador.contar_lineas()}")