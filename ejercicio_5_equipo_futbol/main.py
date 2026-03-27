from equipo_futbol import Jugador, EquipoDeFutbol

def main():
    print("=" * 55)
    print("   SISTEMA DE FÚTBOL - AGREGACIÓN")
    print("=" * 55)

    
    j1 = Jugador("James Rodríguez", "Mediocampista", 32, 10)
    j2 = Jugador("Falcao García", "Delantero", 37, 9)
    j3 = Jugador("Davinson Sánchez", "Defensa", 27, 4)
    j4 = Jugador("Luis Díaz", "Delantero", 27, 23)
    j5 = Jugador("Juan Cuadrado", "Volante", 35, 11)
    j6 = Jugador("Carlos Bacca", "Delantero", 37, 7)

    print("\n JUGADORES (sin equipo aún):")
    for j in [j1, j2, j3, j4, j5, j6]:
        print(f"   {j}")

    equipo1 = EquipoDeFutbol("Millonarios FC", "Bogotá", "Alberto Gamero")
    equipo2 = EquipoDeFutbol("Atlético Nacional", "Medellín", "Jhon Bodmer")

    print("\n➕ ASIGNANDO JUGADORES:")
    print(equipo1.agregar_jugador(j1))
    print(equipo1.agregar_jugador(j2))
    print(equipo1.agregar_jugador(j3))
    print(equipo2.agregar_jugador(j4))
    print(equipo2.agregar_jugador(j5))
    print(equipo2.agregar_jugador(j6))
    print(equipo1.agregar_jugador(j1))  

    equipo1.mostrar_plantilla()
    equipo2.mostrar_plantilla()

    print("\n TRANSFERENCIAS:")
    print(equipo1.remover_jugador(j2))
    print(equipo2.agregar_jugador(j2))
    print(equipo1.remover_jugador(j5))  

    print("\n PLANTILLAS ACTUALIZADAS:")
    equipo1.mostrar_plantilla()
    equipo2.mostrar_plantilla()

    
    print(f"\n Estado de Falcao (fuera de Millonarios): {j2}")

if __name__ == "__main__":
    main()
