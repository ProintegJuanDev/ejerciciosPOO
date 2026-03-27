from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, nombre, edad, especie):
        self.__nombre = nombre
        self.__edad = edad
        self.__especie = especie

    def get_nombre(self):
        return self.__nombre

    def get_edad(self):
        return self.__edad

    def get_especie(self):
        return self.__especie

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_edad(self, edad):
        if edad >= 0:
            self.__edad = edad

    def set_especie(self, especie):
        self.__especie = especie

    def hacer_sonido(self):
        pass

    def comer(self):
        pass

    def mostrar_info(self):
        print("  " + self.__class__.__name__ + ": " + self.__nombre)
        print("     Especie: " + self.__especie + " | Edad: " + str(self.__edad) + " años")

    def __str__(self):
        return self.__class__.__name__ + ": " + self.__nombre + " (" + self.__especie + ", " + str(self.__edad) + " años)"


class Mamifero(Animal):
    def __init__(self, nombre, edad, especie, tipo_pelaje):
        super().__init__(nombre, edad, especie)
        self.__tipo_pelaje = tipo_pelaje

    def get_tipo_pelaje(self):
        return self.__tipo_pelaje

    def set_tipo_pelaje(self, pelaje):
        self.__tipo_pelaje = pelaje

    def amamantar(self):
        return self.get_nombre() + " está amamantando a sus crías."

    def mostrar_info(self):
        super().mostrar_info()
        print("     Tipo: Mamífero | Pelaje: " + self.__tipo_pelaje)


class Ave(Animal):
    def __init__(self, nombre, edad, especie, envergadura_alas):
        super().__init__(nombre, edad, especie)
        self.__envergadura_alas = envergadura_alas

    def get_envergadura_alas(self):
        return self.__envergadura_alas

    def set_envergadura_alas(self, envergadura):
        if envergadura > 0:
            self.__envergadura_alas = envergadura

    def volar(self):
        return self.get_nombre() + " vuela extendiendo sus alas " + str(self.__envergadura_alas) + "m."

    def mostrar_info(self):
        super().mostrar_info()
        print("     Tipo: Ave | Envergadura: " + str(self.__envergadura_alas) + "m")


class Leon(Mamifero):
    def __init__(self, nombre, edad, es_macho):
        super().__init__(nombre, edad, "Panthera leo", "Corto y dorado")
        self.__es_macho = es_macho

    def get_es_macho(self):
        return self.__es_macho

    def hacer_sonido(self):
        return self.get_nombre() + " RUGE ferozmente: ¡ROAAAAR!"

    def comer(self):
        return self.get_nombre() + " devora su presa (carne)."

    def mostrar_info(self):
        super().mostrar_info()
        if self.__es_macho:
            genero = "Macho con melena"
        else:
            genero = "Hembra"
        print("     Género: " + genero)


class Elefante(Mamifero):
    def __init__(self, nombre, edad, peso_kg):
        super().__init__(nombre, edad, "Loxodonta africana", "Escaso y grisáceo")
        self.__peso_kg = peso_kg

    def get_peso_kg(self):
        return self.__peso_kg

    def set_peso_kg(self, peso):
        if peso > 0:
            self.__peso_kg = peso

    def hacer_sonido(self):
        return self.get_nombre() + " trompetea: ¡PAAAAH!"

    def comer(self):
        kg_dia = int(self.__peso_kg * 0.04)
        return self.get_nombre() + " come hojas y frutas (" + str(kg_dia) + " kg/día)."

    def mostrar_info(self):
        super().mostrar_info()
        print("     Peso: " + str(self.__peso_kg) + " kg")


class Aguila(Ave):
    def __init__(self, nombre, edad, tipo):
        super().__init__(nombre, edad, "Aquila chrysaetos", 2.1)
        self.__tipo = tipo

    def get_tipo(self):
        return self.__tipo

    def hacer_sonido(self):
        return self.get_nombre() + " grita: ¡KEEE-KEEE!"

    def comer(self):
        return self.get_nombre() + " caza y devora pequeños mamíferos."

    def mostrar_info(self):
        super().mostrar_info()
        print("     Tipo: " + self.__tipo)


class Flamenco(Ave):
    def __init__(self, nombre, edad):
        super().__init__(nombre, edad, "Phoenicopterus roseus", 1.5)
        self.__color = "Rosa"

    def get_color(self):
        return self.__color

    def hacer_sonido(self):
        return self.get_nombre() + " llama: ¡HONK-HONK!"

    def comer(self):
        return self.get_nombre() + " filtra camarones y algas."

    def mostrar_info(self):
        super().mostrar_info()
        print("     Color: " + self.__color)