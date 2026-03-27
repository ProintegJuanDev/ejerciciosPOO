from abc import ABC, abstractmethod
import math

class FormaGeometrica(ABC):
    def __init__(self, color):
        self.__color = color

    def get_color(self):
        return self.__color

    def set_color(self, color):
        self.__color = color

    @abstractmethod
    def calcular_area(self):
        pass

    @abstractmethod
    def mostrar_info(self):
        pass

    def __str__(self):
        return "Forma " + self.__class__.__name__ + " | Color: " + self.__color + " | Area: " + str(round(self.calcular_area(), 2))


class Circulo(FormaGeometrica):
    def __init__(self, color, radio):
        super().__init__(color)
        self.__radio = radio

    def get_radio(self):
        return self.__radio

    def set_radio(self, radio):
        if radio > 0:
            self.__radio = radio

    def calcular_area(self):
        return math.pi * self.__radio ** 2

    def mostrar_info(self):
        print("Circulo:")
        print("   Color: " + self.get_color())
        print("   Radio: " + str(self.__radio) + " cm")
        print("   Area: " + str(round(self.calcular_area(), 2)) + " cm2")
        print("   Circunferencia: " + str(round(2 * math.pi * self.__radio, 2)) + " cm")


class Rectangulo(FormaGeometrica):
    def __init__(self, color, largo, ancho):
        super().__init__(color)
        self.__largo = largo
        self.__ancho = ancho

    def get_largo(self):
        return self.__largo

    def get_ancho(self):
        return self.__ancho

    def set_largo(self, largo):
        if largo > 0:
            self.__largo = largo

    def set_ancho(self, ancho):
        if ancho > 0:
            self.__ancho = ancho

    def calcular_area(self):
        return self.__largo * self.__ancho

    def calcular_perimetro(self):
        return 2 * (self.__largo + self.__ancho)

    def mostrar_info(self):
        print("Rectangulo:")
        print("   Color: " + self.get_color())
        print("   Largo: " + str(self.__largo) + " cm | Ancho: " + str(self.__ancho) + " cm")
        print("   Area: " + str(round(self.calcular_area(), 2)) + " cm2")
        print("   Perimetro: " + str(round(self.calcular_perimetro(), 2)) + " cm")