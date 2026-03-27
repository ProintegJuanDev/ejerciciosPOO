from cuenta_bancaria import CuentaBancaria

def main():
    print("=" * 50)
    print("   SISTEMA BANCARIO - CUENTAS DE AHORRO")
    print("=" * 50)


    cuenta1 = CuentaBancaria("001-2024", "Ana García", 1000.0)
    cuenta2 = CuentaBancaria("002-2024", "Carlos López", 500.0)
    cuenta3 = CuentaBancaria("003-2024", "María Torres", 2500.0)
    cuenta4 = CuentaBancaria("004-2024", "Luis Martínez", 0.0)

    print("\n ESTADO INICIAL DE CUENTAS:")
    for c in [cuenta1, cuenta2, cuenta3, cuenta4]:
        print(f"   {c}")

    print("\n OPERACIONES EN CUENTA 1 (Ana García):")
    print(cuenta1.depositar(500))
    print(cuenta1.retirar(200))
    print(cuenta1.retirar(2000))  
    print(cuenta1.consultar_saldo())

    print("\n OPERACIONES EN CUENTA 4 (Luis Martínez):")
    print(cuenta4.retirar(100))   
    print(cuenta4.depositar(-50)) 
    print(cuenta4.depositar(800))
    print(cuenta4.retirar(300))
    print(cuenta4.consultar_saldo())

    cuenta1.mostrar_historial()
    cuenta4.mostrar_historial()

    print("\n ESTADO FINAL DE CUENTAS:")
    for c in [cuenta1, cuenta2, cuenta3, cuenta4]:
        print(f"   {c}")

if __name__ == "__main__":
    main()
