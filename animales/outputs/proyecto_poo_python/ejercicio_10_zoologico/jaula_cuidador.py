from animales import Animal

class Cuidador:
   
    def __init__(self, nombre: str, anios_experiencia: int):
        self.__nombre = nombre
        self.__anios_experiencia = anios_experiencia

    def get_nombre(self):
        return self.__nombre

    def get_anios_experiencia(self):
        return self.__anios_experiencia

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_anios_experiencia(self, anios):
        if anios >= 0:
            self.__anios_experiencia = anios

    def __str__(self):
        return "Cuidador: " + self.__nombre + " | " + str(self.__anios_experiencia) + " años de experiencia"


class Jaula:
    def __init__(self, numero: int, capacidad: int):
        self.__numero = numero
        self.__capacidad = capacidad
        self.__animales = []
        self.__cuidador = None

    def get_numero(self):
        return self.__numero

    def get_capacidad(self):
        return self.__capacidad

    def get_animales(self):
        return self.__animales.copy()

    def get_cuidador(self):
        return self.__cuidador

    def set_numero(self, numero):
        self.__numero = numero

    def set_capacidad(self, capacidad):
        if capacidad > 0:
            self.__capacidad = capacidad

    def set_cuidador(self, cuidador):
        self.__cuidador = cuidador

    def agregar_animal(self, animal):
        if len(self.__animales) >= self.__capacidad:
            return "Jaula #" + str(self.__numero) + " llena. Capacidad maxima: " + str(self.__capacidad)
        self.__animales.append(animal)
        return animal.get_nombre() + " ingreso a la jaula #" + str(self.__numero)

    def remover_animal(self, animal):
        if animal in self.__animales:
            self.__animales.remove(animal)
            return animal.get_nombre() + " fue retirado de la jaula #" + str(self.__numero)
        return animal.get_nombre() + " no esta en la jaula #" + str(self.__numero)

    def alimentar_animales(self):
        if len(self.__animales) == 0:
            return "Jaula #" + str(self.__numero) + " vacia, nada que alimentar."
        print("Hora de comer en Jaula #" + str(self.__numero) + ":")
        for animal in self.__animales:
            print("   " + animal.comer())

    def hacer_sonar_animales(self):
        if len(self.__animales) == 0:
            return "Jaula #" + str(self.__numero) + " en silencio."
        print("Sonidos de la Jaula #" + str(self.__numero) + ":")
        for animal in self.__animales:
            print("   " + animal.hacer_sonido())

    def mostrar_info(self):
        print("JAULA #" + str(self.__numero) + " | Capacidad: " + str(self.__capacidad) +
              " | Ocupados: " + str(len(self.__animales)) + "/" + str(self.__capacidad))
        if self.__cuidador is None:
            print("   Sin cuidador asignado")
        else:
            print("   " + str(self.__cuidador))
        if len(self.__animales) == 0:
            print("   Sin animales.")
        else:
            print("   Animales:")
            for animal in self.__animales:
                animal.mostrar_info()

    def __str__(self):
        if self.__cuidador is None:
            nombre_cuidador = "N/A"
        else:
            nombre_cuidador = self.__cuidador.get_nombre()
        return "Jaula #" + str(self.__numero) + " | Animales: " + str(len(self.__animales)) + "/" + str(self.__capacidad) + " | Cuidador: " + nombre_cuidador