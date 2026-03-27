class Libro:
    def __init__(self, titulo, autor, anio_publicacion, num_paginas):
        self.__titulo = titulo
        self.__autor = autor
        self.__anio_publicacion = anio_publicacion
        self.__num_paginas = num_paginas
        self.__disponible = True

    def get_titulo(self):
        return self.__titulo

    def get_autor(self):
        return self.__autor

    def get_anio_publicacion(self):
        return self.__anio_publicacion

    def get_num_paginas(self):
        return self.__num_paginas

    def get_disponible(self):
        return self.__disponible

    def set_titulo(self, titulo):
        self.__titulo = titulo

    def set_autor(self, autor):
        self.__autor = autor

    def set_anio_publicacion(self, anio):
        if anio > 0:
            self.__anio_publicacion = anio

    def set_num_paginas(self, paginas):
        if paginas > 0:
            self.__num_paginas = paginas

    def prestar(self):
        if self.__disponible:
            self.__disponible = False
            return "El libro '" + self.__titulo + "' ha sido prestado exitosamente."
        return "El libro '" + self.__titulo + "' no esta disponible para prestamo."

    def devolver(self):
        if not self.__disponible:
            self.__disponible = True
            return "El libro '" + self.__titulo + "' ha sido devuelto exitosamente."
        return "El libro '" + self.__titulo + "' ya estaba disponible."

    def mostrar_info(self):
        if self.__disponible:
            estado = "Disponible"
        else:
            estado = "Prestado"
        print("Titulo: " + self.__titulo)
        print("   Autor: " + self.__autor)
        print("   Anio: " + str(self.__anio_publicacion))
        print("   Paginas: " + str(self.__num_paginas))
        print("   Estado: " + estado)
        print("-" * 40)

    def __str__(self):
        if self.__disponible:
            estado = "Disponible"
        else:
            estado = "Prestado"
        return "Libro: '" + self.__titulo + "' por " + self.__autor + " (" + str(self.__anio_publicacion) + ") - " + estado