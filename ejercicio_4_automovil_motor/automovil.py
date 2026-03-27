class Motor:
    def __init__(self, cilindrada, tipo_combustible, potencia):
        self.__cilindrada = cilindrada
        self.__tipo_combustible = tipo_combustible
        self.__potencia = potencia
        self.__encendido = False

    def get_cilindrada(self):
        return self.__cilindrada

    def get_tipo_combustible(self):
        return self.__tipo_combustible

    def get_potencia(self):
        return self.__potencia

    def get_encendido(self):
        return self.__encendido

    def set_cilindrada(self, cilindrada):
        if cilindrada > 0:
            self.__cilindrada = cilindrada

    def set_tipo_combustible(self, tipo):
        self.__tipo_combustible = tipo

    def set_potencia(self, potencia):
        if potencia > 0:
            self.__potencia = potencia

    def encender(self):
        self.__encendido = True

    def apagar(self):
        self.__encendido = False

    def __str__(self):
        if self.__encendido:
            estado = "Encendido"
        else:
            estado = "Apagado"
        return "Motor: " + str(self.__cilindrada) + "L | " + self.__tipo_combustible + " | " + str(self.__potencia) + "HP | Estado: " + estado


class Automovil:
    def __init__(self, marca, modelo, anio, color, cilindrada, tipo_combustible, potencia):
        self.__marca = marca
        self.__modelo = modelo
        self.__anio = anio
        self.__color = color
        self.__motor = Motor(cilindrada, tipo_combustible, potencia)
        self.__velocidad = 0

    def get_marca(self):
        return self.__marca

    def get_modelo(self):
        return self.__modelo

    def get_anio(self):
        return self.__anio

    def get_color(self):
        return self.__color

    def get_motor(self):
        return self.__motor

    def get_velocidad(self):
        return self.__velocidad

    def set_marca(self, marca):
        self.__marca = marca

    def set_modelo(self, modelo):
        self.__modelo = modelo

    def set_color(self, color):
        self.__color = color

    def set_anio(self, anio):
        if anio > 1886:
            self.__anio = anio

    def encender(self):
        if not self.__motor.get_encendido():
            self.__motor.encender()
            return self.__marca + " " + self.__modelo + " encendido. Motor rugiendo!"
        return "El " + self.__marca + " " + self.__modelo + " ya estaba encendido."

    def apagar(self):
        if self.__motor.get_encendido():
            self.__motor.apagar()
            self.__velocidad = 0
            return self.__marca + " " + self.__modelo + " apagado."
        return "El " + self.__marca + " " + self.__modelo + " ya estaba apagado."

    def acelerar(self, incremento):
        if not self.__motor.get_encendido():
            return "No puedes acelerar, el auto esta apagado."
        self.__velocidad += incremento
        return "Acelerando... Velocidad actual: " + str(self.__velocidad) + " km/h"

    def mostrar_info(self):
        print(self.__marca + " " + self.__modelo + " " + str(self.__anio))
        print("   Color: " + self.__color)
        print("   Velocidad: " + str(self.__velocidad) + " km/h")
        print("   " + str(self.__motor))

    def __str__(self):
        return self.__color + " " + self.__marca + " " + self.__modelo + " (" + str(self.__anio) + ")"