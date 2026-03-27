from datetime import date

class CuentaBancaria:
    def __init__(self, numero_cuenta, titular, saldo_inicial=0.0):
        self.__numero_cuenta = numero_cuenta
        self.__titular = titular
        self.__saldo = saldo_inicial
        self.__fecha_apertura = date.today()
        self.__historial = []

    def get_numero_cuenta(self):
        return self.__numero_cuenta

    def get_titular(self):
        return self.__titular

    def get_saldo(self):
        return self.__saldo

    def get_fecha_apertura(self):
        return self.__fecha_apertura

    def get_historial(self):
        return self.__historial.copy()

    def set_titular(self, titular):
        if titular and len(titular.strip()) > 0:
            self.__titular = titular

    def set_numero_cuenta(self, numero):
        self.__numero_cuenta = numero

    def depositar(self, monto):
        if monto <= 0:
            return "El monto a depositar debe ser mayor a cero."
        self.__saldo += monto
        self.__historial.append("Deposito: +$" + str(round(monto, 2)) + " | Saldo: $" + str(round(self.__saldo, 2)))
        return "Deposito exitoso de $" + str(round(monto, 2)) + ". Saldo actual: $" + str(round(self.__saldo, 2))

    def retirar(self, monto):
        if monto <= 0:
            return "El monto a retirar debe ser mayor a cero."
        if monto > self.__saldo:
            return "Saldo insuficiente. Saldo disponible: $" + str(round(self.__saldo, 2))
        self.__saldo -= monto
        self.__historial.append("Retiro: -$" + str(round(monto, 2)) + " | Saldo: $" + str(round(self.__saldo, 2)))
        return "Retiro exitoso de $" + str(round(monto, 2)) + ". Saldo actual: $" + str(round(self.__saldo, 2))

    def consultar_saldo(self):
        return "Cuenta " + self.__numero_cuenta + " | Titular: " + self.__titular + " | Saldo: $" + str(round(self.__saldo, 2))

    def mostrar_historial(self):
        print("Historial de cuenta " + self.__numero_cuenta + " - " + self.__titular + ":")
        if len(self.__historial) == 0:
            print("   Sin movimientos registrados.")
        for mov in self.__historial:
            print("   " + mov)

    def __str__(self):
        return "Cuenta #" + self.__numero_cuenta + " | " + self.__titular + " | Saldo: $" + str(round(self.__saldo, 2))