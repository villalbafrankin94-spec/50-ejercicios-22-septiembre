class CuentaBanco:
    def __init__(self, saldo=0):
        self.__saldo = saldo

    def depositar(self, monto):
        if monto > 0:
            self.__saldo += monto

    def retirar(self, monto):
        if 0 < monto <= self.__saldo:
            self.__saldo -= monto
        else:
            print("Fondos insuficientes.")

    def consultar_saldo(self):
        return self.__saldo

cuenta = CuentaBanco(1000)
cuenta.depositar(200)
cuenta.retirar(500)
print(cuenta.consultar_saldo())