from zoologico import Zoologico
from jaula_cuidador import Cuidador
from animales import Leon, Elefante, Aguila, Flamenco

def main():
    print("=" * 60)
    print("   ZOOLÓGICO - HERENCIA COMPLEJA Y COMPOSICIÓN")
    print("=" * 60)

    zoo = Zoologico("Bioparque La Reserva", "Bogotá")
    print(f"\n Creado: {zoo}")

  
    c1 = Cuidador("Pedro Hernández", 8)
    c2 = Cuidador("Luisa Mendoza", 5)
    c3 = Cuidador("Andrés Castillo", 12)

    print("\n CUIDADORES REGISTRADOS:")
    print(f"   {c1}")
    print(f"   {c2}")
    print(f"   {c3}")

    jaula1 = zoo.crear_jaula(1, 3)
    jaula2 = zoo.crear_jaula(2, 2)
    jaula3 = zoo.crear_jaula(3, 4)


    jaula1.set_cuidador(c1)
    jaula2.set_cuidador(c2)
    jaula3.set_cuidador(c3)


    leon1   = Leon("Simba", 5, True)
    leon2   = Leon("Nala", 4, False)
    elef1   = Elefante("Dumbo", 12, 4200)
    elef2   = Elefante("Jumbo", 20, 5800)


    aguila1  = Aguila("Zeus", 3, "Águila Real")
    aguila2  = Aguila("Hera", 2, "Águila Calva")
    flam1    = Flamenco("Rosita", 4)
    flam2    = Flamenco("Coral", 6)


    print("\n ASIGNANDO ANIMALES A JAULAS:")
    print(jaula1.agregar_animal(leon1))
    print(jaula1.agregar_animal(leon2))
    print(jaula1.agregar_animal(elef1))
    print(jaula1.agregar_animal(elef2))   

    print(jaula2.agregar_animal(elef1))
    print(jaula2.agregar_animal(elef2))

    print(jaula3.agregar_animal(aguila1))
    print(jaula3.agregar_animal(aguila2))
    print(jaula3.agregar_animal(flam1))
    print(jaula3.agregar_animal(flam2))


    zoo.mostrar_zoo()


    zoo.hora_de_sonidos()
    zoo.hora_de_alimentacion()


    print("\n COMPORTAMIENTOS ESPECÍFICOS POR TIPO:")
    print(f"\n   Mamíferos amamantando:")
    print(f"   {leon1.amamantar()}")
    print(f"   {elef1.amamantar()}")

    print(f"\n   Aves volando:")
    print(f"   {aguila1.volar()}")
    print(f"   {flam1.volar()}")

 
    print("\n VERIFICACIÓN DE JERARQUÍA (isinstance):")
    animales = [leon1, leon2, elef1, elef2, aguila1, aguila2, flam1, flam2]
    from animales import Mamifero, Ave, Animal
    mamiferos = [a for a in animales if isinstance(a, Mamifero)]
    aves      = [a for a in animales if isinstance(a, Ave)]
    print(f"   Total animales: {len(animales)}")
    print(f"   Mamíferos: {len(mamiferos)} → {[m.get_nombre() for m in mamiferos]}")
    print(f"   Aves: {len(aves)} → {[a.get_nombre() for a in aves]}")

    print(f"\n RESUMEN FINAL: {zoo}")
    print(f"   Total animales en el zoo: {zoo.total_animales()}")

if __name__ == "__main__":
    main()
