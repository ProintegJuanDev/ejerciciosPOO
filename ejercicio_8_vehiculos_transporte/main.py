from vehiculos import VehiculoTerrestre, VehiculoAcuatico

def main():
    print("=" * 55)
    print("   VEHÍCULOS DE TRANSPORTE - HERENCIA MÚLTIPLE")
    print("=" * 55)


    auto = VehiculoTerrestre("Toyota", "Land Cruiser", 7, 4)
    moto = VehiculoTerrestre("Honda", "Gold Wing", 2, 2)
    barco = VehiculoAcuatico("Beneteau", "Oceanis 51", 8, "Vela")
    lancha = VehiculoAcuatico("Yamaha", "AR195", 8, "Motor")

    print("\n🌍 FLOTA DE VEHÍCULOS:")
    print("-" * 40)
    auto.mostrar_info()
    print("-" * 40)
    moto.mostrar_info()
    print("-" * 40)
    barco.mostrar_info()
    print("-" * 40)
    lancha.mostrar_info()

    print("\n  OPERACIONES TERRESTRES:")
    print(auto.moverse())
    print(moto.moverse())
    print(auto.frenar())
    print(moto.frenar())

    print("\n⚓ OPERACIONES ACUÁTICAS:")
    print(barco.moverse())
    print(barco.anclar())
    print(barco.moverse())      
    print(barco.levar_ancla())
    print(barco.moverse())
    print(lancha.moverse())


    print("\n POLIMORFISMO - moverse() en todos los vehículos:")
    vehiculos = [auto, moto, barco, lancha]
    for v in vehiculos:
        print(f"   {v.moverse()}")

if __name__ == "__main__":
    main()
