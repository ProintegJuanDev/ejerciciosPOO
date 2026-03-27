from abc import ABC, abstractmethod

class Empleado(ABC):
    def __init__(self, nombre, empleado_id, salario_base):
        self.__nombre = nombre
        self.__empleado_id = empleado_id
        self.__salario_base = salario_base

    def get_nombre(self):
        return self.__nombre

    def get_empleado_id(self):
        return self.__empleado_id

    def get_salario_base(self):
        return self.__salario_base

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_empleado_id(self, emp_id):
        self.__empleado_id = emp_id

    def set_salario_base(self, salario):
        if salario >= 0:
            self.__salario_base = salario

    @abstractmethod
    def calcular_salario(self):
        pass

    def mostrar_info(self):
        print(self.__class__.__name__ + ": " + self.__nombre + " | ID: " + self.__empleado_id)
        print("   Salario Base: $" + str(round(self.__salario_base, 2)))
        print("   Salario Total: $" + str(round(self.calcular_salario(), 2)))

    def __str__(self):
        return self.__class__.__name__ + ": " + self.__nombre + " | ID: " + self.__empleado_id + " | Salario: $" + str(round(self.calcular_salario(), 2))


class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, nombre, empleado_id, salario_mensual):
        super().__init__(nombre, empleado_id, salario_mensual)
        self.__salario_mensual = salario_mensual
        self.__beneficios = salario_mensual * 0.10

    def get_salario_mensual(self):
        return self.__salario_mensual

    def get_beneficios(self):
        return self.__beneficios

    def set_salario_mensual(self, salario):
        if salario >= 0:
            self.__salario_mensual = salario
            self.set_salario_base(salario)
            self.__beneficios = salario * 0.10

    def calcular_salario(self):
        return self.__salario_mensual + self.__beneficios

    def mostrar_info(self):
        super().mostrar_info()
        print("   Tipo: Tiempo Completo")
        print("   Salario Mensual: $" + str(round(self.__salario_mensual, 2)))
        print("   Beneficios (10%): $" + str(round(self.__beneficios, 2)))


class EmpleadoPorHoras(Empleado):
    def __init__(self, nombre, empleado_id, tarifa_hora, horas_trabajadas):
        super().__init__(nombre, empleado_id, tarifa_hora)
        self.__tarifa_hora = tarifa_hora
        self.__horas_trabajadas = horas_trabajadas

    def get_tarifa_hora(self):
        return self.__tarifa_hora

    def get_horas_trabajadas(self):
        return self.__horas_trabajadas

    def set_tarifa_hora(self, tarifa):
        if tarifa >= 0:
            self.__tarifa_hora = tarifa
            self.set_salario_base(tarifa)

    def set_horas_trabajadas(self, horas):
        if horas >= 0:
            self.__horas_trabajadas = horas

    def calcular_salario(self):
        salario_normal = self.__tarifa_hora * min(self.__horas_trabajadas, 160)
        horas_extra = max(0, self.__horas_trabajadas - 160)
        pago_extra = horas_extra * self.__tarifa_hora * 1.5
        return salario_normal + pago_extra

    def mostrar_info(self):
        super().mostrar_info()
        print("   Tipo: Por Horas")
        print("   Tarifa/Hora: $" + str(round(self.__tarifa_hora, 2)))
        print("   Horas Trabajadas: " + str(self.__horas_trabajadas))
        horas_extra = max(0, self.__horas_trabajadas - 160)
        if horas_extra > 0:
            print("   Horas Extra: " + str(horas_extra) + " (x1.5)")