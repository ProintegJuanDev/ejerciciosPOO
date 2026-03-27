from pedidos import Producto, Cliente, Pedido

def main():
    print("=" * 55)
    print("   SISTEMA DE PEDIDOS - COMPOSICIÓN Y ASOCIACIÓN")
    print("=" * 55)


    prod1 = Producto("Laptop Dell XPS", "LAP001", 3_500_000)
    prod2 = Producto("Mouse Inalámbrico", "MOU001", 85_000)
    prod3 = Producto("Teclado Mecánico", "TEC001", 250_000)
    prod4 = Producto("Monitor 27 pulgadas", "MON001", 1_200_000)
    prod5 = Producto("Auriculares Sony", "AUR001", 350_000)

    print("\n PRODUCTOS DISPONIBLES:")
    for p in [prod1, prod2, prod3, prod4, prod5]:
        print(f"   {p}")

    cli1 = Cliente("Diana Morales", "diana@email.com", "310-555-0001")
    cli2 = Cliente("Santiago Ríos", "srios@email.com", "315-555-0002")
    cli3 = Cliente("Elena Vargas", "evargas@email.com", "320-555-0003")
    cli4 = Cliente("Tomás Herrera", "therrera@email.com", "318-555-0004")


    ped1 = Pedido(cli1)
    ped1.agregar_item(prod1, 1)
    ped1.agregar_item(prod2, 2)
    ped1.agregar_item(prod3, 1)

    ped2 = Pedido(cli2)
    ped2.agregar_item(prod4, 1)
    ped2.agregar_item(prod5, 1)

    ped3 = Pedido(cli3)
    ped3.agregar_item(prod1, 2)
    ped3.agregar_item(prod4, 2)

    ped4 = Pedido(cli4)
    ped4.agregar_item(prod2, 3)
    ped4.agregar_item(prod3, 1)
    ped4.agregar_item(prod5, 2)


    ped1.mostrar_factura()
    ped2.mostrar_factura()
    ped3.mostrar_factura()
    ped4.mostrar_factura()

    print("\n RESUMEN DE CLIENTES Y PEDIDOS:")
    for cli in [cli1, cli2, cli3, cli4]:
        pedidos_cli = cli.get_pedidos()
        total_cliente = sum(p.calcular_total() for p in pedidos_cli)
        print(f"   {cli} | Pedidos: {len(pedidos_cli)} | Total gastado: ${total_cliente:,.2f}")

if __name__ == "__main__":
    main()
