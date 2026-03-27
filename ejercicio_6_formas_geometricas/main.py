from formas import Circulo, Rectangulo

def main():
    print("=" * 55)
    print("   FORMAS GEOMÉTRICAS - HERENCIA Y POLIMORFISMO")
    print("=" * 55)

    c1 = Circulo("Rojo", 5.0)
    c2 = Circulo("Azul", 3.5)
    r1 = Rectangulo("Verde", 10.0, 4.0)
    r2 = Rectangulo("Amarillo", 6.5, 2.5)

    print("\n📐 INFORMACIÓN DE FORMAS:")
    print("-" * 40)
    c1.mostrar_info()
    print("-" * 40)
    c2.mostrar_info()
    print("-" * 40)
    r1.mostrar_info()
    print("-" * 40)
    r2.mostrar_info()

  
    print("\n POLIMORFISMO - Calculando áreas de todas las formas:")
    formas = [c1, c2, r1, r2]
    for forma in formas:
       
        print(f"   {forma}")

    print("\n COMPARACIÓN DE ÁREAS:")
    formas_ordenadas = sorted(formas, key=lambda f: f.calcular_area(), reverse=True)
    for i, forma in enumerate(formas_ordenadas, 1):
        print(f"   {i}. {forma.__class__.__name__} ({forma.get_color()}): {forma.calcular_area():.2f} cm²")

    print(f"\n   Forma con mayor área: {formas_ordenadas[0].__class__.__name__} {formas_ordenadas[0].get_color()}")

if __name__ == "__main__":
    main()
