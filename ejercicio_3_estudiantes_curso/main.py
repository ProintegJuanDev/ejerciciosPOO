from estudiante_curso import Estudiante, Curso

def main():
    print("=" * 55)
    print("   SISTEMA UNIVERSITARIO - ESTUDIANTES Y CURSOS")
    print("=" * 55)

    curso1 = Curso("Programación Orientada a Objetos", "CS101", 3)
    curso2 = Curso("Cálculo Diferencial", "MAT201", 4)
    curso3 = Curso("Bases de Datos", "CS202", 3)
    curso4 = Curso("Física I", "FIS101", 4)

    est1 = Estudiante("Laura Sánchez", "20240001", "Ingeniería de Sistemas")
    est2 = Estudiante("Pedro Gómez", "20240002", "Ingeniería de Sistemas")
    est3 = Estudiante("Valentina Ruiz", "20240003", "Matemáticas")
    est4 = Estudiante("Andrés Castro", "20240004", "Ingeniería Civil")

    print("\n CURSOS DISPONIBLES:")
    for c in [curso1, curso2, curso3, curso4]:
        print(f"   {c}")

    print("\n  MATRÍCULAS:")
    print(est1.matricular(curso1))
    print(est1.matricular(curso2))
    print(est1.matricular(curso3))
    print(est2.matricular(curso1))
    print(est2.matricular(curso3))
    print(est2.matricular(curso4))
    print(est3.matricular(curso2))
    print(est3.matricular(curso4))
    print(est4.matricular(curso2))
    print(est4.matricular(curso4))
    print(est1.matricular(curso1))  

    print("\n RESUMEN POR ESTUDIANTE:")
    for e in [est1, est2, est3, est4]:
        e.mostrar_materias()

    print("\n LISTA DE ESTUDIANTES POR CURSO:")
    for c in [curso1, curso2, curso3, curso4]:
        c.mostrar_lista()

if __name__ == "__main__":
    main()
