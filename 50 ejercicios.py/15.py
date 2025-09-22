import time

class Semaforo:
    def __init__(self):
        self.estado = 'rojo'

    def cambiar_estado(self):
        if self.estado == 'rojo':
            self.estado = 'verde'
        elif self.estado == 'verde':
            self.estado = 'amarillo'
        else:
            self.estado = 'rojo'

    def mostrar_estado(self):
        return f"Estado actual: {self.estado}"
