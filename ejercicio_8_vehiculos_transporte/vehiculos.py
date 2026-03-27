from abc import ABC, abstractmethod

class Vehiculo(ABC):
    def __init__(self, marca, modelo, capacidad_pasajeros):
        self.__marca = marca
        self.__modelo = modelo
        self.__capacidad_pasajeros = capacidad_pasajeros
        self.__en_movimiento = False

    def get_marca(self):
        return self.__marca

    def get_modelo(self):
        return self.__modelo

    def get_capacidad_pasajeros(self):
        return self.__capacidad_pasajeros

    def get_en_movimiento(self):
        return self.__en_movimiento

    def set_marca(self, marca):
        self.__marca = marca

    def set_modelo(self, modelo):
        self.__modelo = modelo

    def set_capacidad_pasajeros(self, cap):
        if cap > 0:
            self.__capacidad_pasajeros = cap

    def set_en_movimiento(self, estado):
        self.__en_movimiento = estado

    @abstractmethod
    def moverse(self):
        pass

    def mostrar_info(self):
        if self.__en_movimiento:
            estado = "En movimiento"
        else:
            estado = "Detenido"
        print(self.__class__.__name__ + ": " + self.__marca + " " + self.__modelo)
        print("   Capacidad: " + str(self.__capacidad_pasajeros) + " pasajeros | Estado: " + estado)

    def __str__(self):
        return self.__class__.__name__ + ": " + self.__marca + " " + self.__modelo + " | Cap: " + str(self.__capacidad_pasajeros)


class VehiculoTerrestre(Vehiculo):
    def __init__(self, marca, modelo, capacidad_pasajeros, num_ruedas):
        super().__init__(marca, modelo, capacidad_pasajeros)
        self.__num_ruedas = num_ruedas
        self.__frenando = False

    def get_num_ruedas(self):
        return self.__num_ruedas

    def set_num_ruedas(self, ruedas):
        if ruedas > 0:
            self.__num_ruedas = ruedas

    def moverse(self):
        self.set_en_movimiento(True)
        self.__frenando = False
        return self.get_marca() + " " + self.get_modelo() + " avanza por la carretera con " + str(self.__num_ruedas) + " ruedas."

    def frenar(self):
        self.__frenando = True
        self.set_en_movimiento(False)
        return self.get_marca() + " " + self.get_modelo() + " ha frenado."

    def mostrar_info(self):
        super().mostrar_info()
        print("   Tipo: Terrestre | Ruedas: " + str(self.__num_ruedas))


class VehiculoAcuatico(Vehiculo):
    def __init__(self, marca, modelo, capacidad_pasajeros, tipo_propulsion):
        super().__init__(marca, modelo, capacidad_pasajeros)
        self.__tipo_propulsion = tipo_propulsion
        self.__anclado = False

    def get_tipo_propulsion(self):
        return self.__tipo_propulsion

    def get_anclado(self):
        return self.__anclado

    def set_tipo_propulsion(self, tipo):
        self.__tipo_propulsion = tipo

    def moverse(self):
        if self.__anclado:
            return self.get_marca() + " " + self.get_modelo() + " no puede moverse, esta anclado."
        self.set_en_movimiento(True)
        return self.get_marca() + " " + self.get_modelo() + " navega usando propulsion " + self.__tipo_propulsion + "."

    def anclar(self):
        self.__anclado = True
        self.set_en_movimiento(False)
        return self.get_marca() + " " + self.get_modelo() + " ha sido anclado."

    def levar_ancla(self):
        self.__anclado = False
        return self.get_marca() + " " + self.get_modelo() + " ha levado anclas, listo para navegar."

    def mostrar_info(self):
        super().mostrar_info()
        if self.__anclado:
            estado_ancla = "Anclado"
        else:
            estado_ancla = "Libre"
        print("   Tipo: Acuatico | Propulsion: " + self.__tipo_propulsion + " | Ancla: " + estado_ancla)