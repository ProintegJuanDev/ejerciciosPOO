class Jugador:
    def __init__(self, nombre, posicion, edad, numero_camiseta):
        self.__nombre = nombre
        self.__posicion = posicion
        self.__edad = edad
        self.__numero_camiseta = numero_camiseta
        self.__equipo_actual = None

    def get_nombre(self):
        return self.__nombre

    def get_posicion(self):
        return self.__posicion

    def get_edad(self):
        return self.__edad

    def get_numero_camiseta(self):
        return self.__numero_camiseta

    def get_equipo_actual(self):
        return self.__equipo_actual

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_posicion(self, posicion):
        self.__posicion = posicion

    def set_edad(self, edad):
        if edad > 0:
            self.__edad = edad

    def set_numero_camiseta(self, numero):
        self.__numero_camiseta = numero

    def set_equipo_actual(self, equipo):
        self.__equipo_actual = equipo

    def __str__(self):
        if self.__equipo_actual is None:
            equipo = "Sin equipo"
        else:
            equipo = self.__equipo_actual.get_nombre()
        return "#" + str(self.__numero_camiseta) + " " + self.__nombre + " | " + self.__posicion + " | " + str(self.__edad) + " años | Equipo: " + equipo


class EquipoDeFutbol:
    def __init__(self, nombre, ciudad, entrenador):
        self.__nombre = nombre
        self.__ciudad = ciudad
        self.__entrenador = entrenador
        self.__jugadores = []

    def get_nombre(self):
        return self.__nombre

    def get_ciudad(self):
        return self.__ciudad

    def get_entrenador(self):
        return self.__entrenador

    def get_jugadores(self):
        return self.__jugadores.copy()

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_ciudad(self, ciudad):
        self.__ciudad = ciudad

    def set_entrenador(self, entrenador):
        self.__entrenador = entrenador

    def agregar_jugador(self, jugador):
        if jugador in self.__jugadores:
            return jugador.get_nombre() + " ya pertenece a " + self.__nombre
        self.__jugadores.append(jugador)
        jugador.set_equipo_actual(self)
        return jugador.get_nombre() + " agregado a " + self.__nombre

    def remover_jugador(self, jugador):
        if jugador in self.__jugadores:
            self.__jugadores.remove(jugador)
            jugador.set_equipo_actual(None)
            return jugador.get_nombre() + " transferido fuera de " + self.__nombre
        return jugador.get_nombre() + " no pertenece a " + self.__nombre

    def mostrar_plantilla(self):
        print(self.__nombre + " | Ciudad: " + self.__ciudad + " | DT: " + self.__entrenador)
        print("   Plantilla (" + str(len(self.__jugadores)) + " jugadores):")
        if len(self.__jugadores) == 0:
            print("   Sin jugadores registrados.")
        for j in self.__jugadores:
            print("   " + str(j))

    def __str__(self):
        return "Equipo: " + self.__nombre + " | " + self.__ciudad + " | DT: " + self.__entrenador + " | Jugadores: " + str(len(self.__jugadores))