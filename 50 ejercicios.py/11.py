class Reloj:
    def __init__(self, hora=0, minuto=0, segundo=0):
        self.hora = hora % 24
        self.minuto = minuto % 60
        self.segundo = segundo % 60

    def mostrar_hora(self):
        return f"{self.hora:02d}:{self.minuto:02d}:{self.segundo:02d}"

    def avanzar_segundo(self):
        self.segundo += 1
        if self.segundo == 60:
            self.segundo = 0
            self.minuto += 1
        if self.minuto == 60:
            self.minuto = 0
            self.hora = (self.hora + 1) % 24
