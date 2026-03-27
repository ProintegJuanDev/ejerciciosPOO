from automovil import Automovil

def main():
    print("=" * 55)
    print("   SISTEMA DE AUTOMÓVILES - COMPOSICIÓN")
    print("=" * 55)


    auto1 = Automovil("Toyota", "Corolla", 2022, "Blanco", 1.8, "Gasolina", 140)
    auto2 = Automovil("Mazda", "CX-5", 2023, "Rojo", 2.5, "Gasolina", 187)
    auto3 = Automovil("Chevrolet", "Spark", 2021, "Azul", 1.2, "Gasolina", 84)
    auto4 = Automovil("Tesla", "Model 3", 2023, "Negro", 0.0, "Eléctrico", 283)

    print("\n FLOTA DE VEHÍCULOS:")
    for auto in [auto1, auto2, auto3, auto4]:
        auto.mostrar_info()

    print("\n  OPERACIONES:")
    print(auto1.encender())
    print(auto1.acelerar(30))
    print(auto1.acelerar(50))
    print(auto1.apagar())
    print(auto1.acelerar(20)) 

    print()
    print(auto4.encender())
    print(auto4.acelerar(60))
    print(auto4.acelerar(40))
    print(auto4.apagar())
    print(auto4.encender())    
    print(auto4.encender())    

    print("\n ESTADO FINAL:")
    for auto in [auto1, auto2, auto3, auto4]:
        auto.mostrar_info()

if __name__ == "__main__":
    main()
