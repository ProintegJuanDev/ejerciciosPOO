from empleados import EmpleadoTiempoCompleto, EmpleadoPorHoras

def main():
    print("=" * 55)
    print("   EMPRESA - HERENCIA Y POLIMORFISMO")
    print("=" * 55)


    emp1 = EmpleadoTiempoCompleto("Carolina Pérez", "ETC001", 3_500_000)
    emp2 = EmpleadoTiempoCompleto("Roberto Silva", "ETC002", 5_200_000)
    emp3 = EmpleadoPorHoras("Miguel Ángel Torres", "EPH001", 25_000, 180)  
    emp4 = EmpleadoPorHoras("Sofía Vargas", "EPH002", 18_000, 140)

    print("\n INFORMACIÓN DETALLADA DE EMPLEADOS:")
    print("=" * 55)
    for emp in [emp1, emp2, emp3, emp4]:
        emp.mostrar_info()
        print("-" * 40)

    print("\n NÓMINA MENSUAL (POLIMORFISMO):")
    empleados = [emp1, emp2, emp3, emp4]
    total_nomina = 0
    for emp in empleados:
        salario = emp.calcular_salario() 
        total_nomina += salario
        print(f"   {emp}")

    print(f"\n  TOTAL NÓMINA: ${total_nomina:,.2f}")

    print("\nEMPLEADO MEJOR PAGADO:")
    mejor_pagado = max(empleados, key=lambda e: e.calcular_salario())
    print(f"   {mejor_pagado.get_nombre()} con ${mejor_pagado.calcular_salario():,.2f}")

if __name__ == "__main__":
    main()
