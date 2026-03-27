from jaula_cuidador import Jaula, Cuidador
from animales import Animal

class Zoologico:
    def __init__(self, nombre: str, ciudad: str):
        self.__nombre = nombre
        self.__ciudad = ciudad
        self.__jaulas = []  


    def get_nombre(self) -> str:
        return self.__nombre

    def get_ciudad(self) -> str:
        return self.__ciudad

    def get_jaulas(self) -> list:
        return self.__jaulas.copy()

  
    def set_nombre(self, nombre: str):
        self.__nombre = nombre

    def set_ciudad(self, ciudad: str):
        self.__ciudad = ciudad


    def crear_jaula(self, numero: int, capacidad: int) -> Jaula:
        jaula = Jaula(numero, capacidad)
        self.__jaulas.append(jaula)
        return jaula

    def buscar_jaula(self, numero: int) -> Jaula:
        for i in self.__jaulas:
            if i.get_numero() == numero:
                return i
        return None

    def total_animales(self) -> int:
        return sum(len(j.get_animales()) for j in self.__jaulas)

    def mostrar_zoo(self):
        print(f"\n{'='*60}")
        print(f" ZOOLÓGICO: {self.__nombre} | {self.__ciudad}")
        print(f"  Jaulas: {len(self.__jaulas)} | Total animales: {self.total_animales()}")
        print(f"{'='*60}")
        for jaula in self.__jaulas:
            jaula.mostrar_info()

    def hora_de_alimentacion(self):
        print(f"\n{'='*60}")
        print(f"  HORA DE ALIMENTACIÓN EN {self.__nombre}")
        print(f"{'='*60}")
        for jaula in self.__jaulas:
            print(jaula.alimentar_animales())

    def hora_de_sonidos(self):
        print(f"\n{'='*60}")
        print(f" HORA DE SONIDOS EN {self.__nombre}")
        print(f"{'='*60}")
        for jaula in self.__jaulas:
            print(jaula.hacer_sonar_animales())

    def __str__(self) -> str:
        return f"Zoológico: {self.__nombre} | {self.__ciudad} | {len(self.__jaulas)} jaulas"
