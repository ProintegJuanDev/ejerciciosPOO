class Curso:
    def __init__(self, nombre, codigo, creditos):
        self.__nombre = nombre
        self.__codigo = codigo
        self.__creditos = creditos
        self.__estudiantes = []

    def get_nombre(self):
        return self.__nombre

    def get_codigo(self):
        return self.__codigo

    def get_creditos(self):
        return self.__creditos

    def get_estudiantes(self):
        return self.__estudiantes.copy()

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_codigo(self, codigo):
        self.__codigo = codigo

    def set_creditos(self, creditos):
        if creditos > 0:
            self.__creditos = creditos

    def agregar_estudiante(self, estudiante):
        if estudiante not in self.__estudiantes:
            self.__estudiantes.append(estudiante)

    def mostrar_lista(self):
        print("Curso: " + self.__nombre + " (" + self.__codigo + ") - " + str(self.__creditos) + " creditos")
        print("   Estudiantes inscritos (" + str(len(self.__estudiantes)) + "):")
        for e in self.__estudiantes:
            print("   " + e.get_nombre() + " [" + e.get_codigo_estudiantil() + "] - " + e.get_carrera())

    def __str__(self):
        return "Curso: " + self.__nombre + " | Codigo: " + self.__codigo + " | Creditos: " + str(self.__creditos)


class Estudiante:
    def __init__(self, nombre, codigo_estudiantil, carrera):
        self.__nombre = nombre
        self.__codigo_estudiantil = codigo_estudiantil
        self.__carrera = carrera
        self.__cursos = []

    def get_nombre(self):
        return self.__nombre

    def get_codigo_estudiantil(self):
        return self.__codigo_estudiantil

    def get_carrera(self):
        return self.__carrera

    def get_cursos(self):
        return self.__cursos.copy()

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_carrera(self, carrera):
        self.__carrera = carrera

    def set_codigo_estudiantil(self, codigo):
        self.__codigo_estudiantil = codigo

    def matricular(self, curso):
        if curso not in self.__cursos:
            self.__cursos.append(curso)
            curso.agregar_estudiante(self)
            return self.__nombre + " matriculado en " + curso.get_nombre()
        return self.__nombre + " ya esta matriculado en " + curso.get_nombre()

    def mostrar_materias(self):
        print("Estudiante: " + self.__nombre + " | Codigo: " + self.__codigo_estudiantil + " | Carrera: " + self.__carrera)
        print("   Cursos matriculados (" + str(len(self.__cursos)) + "):")
        total_creditos = 0
        for c in self.__cursos:
            print("   " + c.get_nombre() + " (" + c.get_codigo() + ") - " + str(c.get_creditos()) + " creditos")
            total_creditos += c.get_creditos()
        print("   Total creditos: " + str(total_creditos))

    def __str__(self):
        return "Estudiante: " + self.__nombre + " | " + self.__codigo_estudiantil + " | " + self.__carrera