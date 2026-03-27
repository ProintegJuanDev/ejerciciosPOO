from libro import Libro

def main():
    print("=" * 50)
    print("   SISTEMA DE BIBLIOTECA")
    print("=" * 50)


    libro1 = Libro("Cien Años de Soledad", "Gabriel García Márquez", 1967, 471)
    libro2 = Libro("El Quijote", "Miguel de Cervantes", 1605, 863)
    libro3 = Libro("1984", "George Orwell", 1949, 328)
    libro4 = Libro("El Principito", "Antoine de Saint-Exupéry", 1943, 96)

    print("\n CATÁLOGO INICIAL:")
    print("-" * 40)
    libro1.mostrar_info()
    libro2.mostrar_info()
    libro3.mostrar_info()
    libro4.mostrar_info()

    print("\n OPERACIONES DE PRÉSTAMO:")
    print(libro1.prestar())
    print(libro3.prestar())
    print(libro1.prestar())  

    print("\n OPERACIONES DE DEVOLUCIÓN:")
    print(libro1.devolver())
    print(libro2.devolver()) 

    print("\n CATÁLOGO ACTUALIZADO:")
    print("-" * 40)
    for libro in [libro1, libro2, libro3, libro4]:
        print(libro)

if __name__ == "__main__":
    main()
