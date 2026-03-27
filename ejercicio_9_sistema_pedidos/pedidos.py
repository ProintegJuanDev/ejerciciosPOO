from datetime import date

class Producto:
    def __init__(self, nombre, codigo, precio_unitario):
        self.__nombre = nombre
        self.__codigo = codigo
        self.__precio_unitario = precio_unitario

    def get_nombre(self):
        return self.__nombre

    def get_codigo(self):
        return self.__codigo

    def get_precio_unitario(self):
        return self.__precio_unitario

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_codigo(self, codigo):
        self.__codigo = codigo

    def set_precio_unitario(self, precio):
        if precio >= 0:
            self.__precio_unitario = precio

    def __str__(self):
        return "Producto: " + self.__nombre + " [" + self.__codigo + "] | Precio: $" + str(round(self.__precio_unitario, 2))


class ItemPedido:
    def __init__(self, producto, cantidad):
        self.__producto = producto
        self.__cantidad = cantidad
        self.__precio_unitario = producto.get_precio_unitario()

    def get_producto(self):
        return self.__producto

    def get_cantidad(self):
        return self.__cantidad

    def get_precio_unitario(self):
        return self.__precio_unitario

    def set_cantidad(self, cantidad):
        if cantidad > 0:
            self.__cantidad = cantidad

    def calcular_subtotal(self):
        return self.__precio_unitario * self.__cantidad

    def __str__(self):
        return "  " + self.__producto.get_nombre() + " x" + str(self.__cantidad) + " @ $" + str(round(self.__precio_unitario, 2)) + " = $" + str(round(self.calcular_subtotal(), 2))


class Cliente:
    def __init__(self, nombre, email, telefono):
        self.__nombre = nombre
        self.__email = email
        self.__telefono = telefono
        self.__pedidos = []

    def get_nombre(self):
        return self.__nombre

    def get_email(self):
        return self.__email

    def get_telefono(self):
        return self.__telefono

    def get_pedidos(self):
        return self.__pedidos.copy()

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_email(self, email):
        self.__email = email

    def set_telefono(self, telefono):
        self.__telefono = telefono

    def agregar_pedido(self, pedido):
        self.__pedidos.append(pedido)

    def __str__(self):
        return "Cliente: " + self.__nombre + " | " + self.__email + " | " + self.__telefono


class Pedido:
    _contador = 1

    def __init__(self, cliente):
        self.__numero_pedido = "PED-" + str(Pedido._contador).zfill(4)
        Pedido._contador += 1
        self.__cliente = cliente
        self.__fecha = date.today()
        self.__items = []
        cliente.agregar_pedido(self)

    def get_numero_pedido(self):
        return self.__numero_pedido

    def get_cliente(self):
        return self.__cliente

    def get_fecha(self):
        return self.__fecha

    def get_items(self):
        return self.__items.copy()

    def set_fecha(self, fecha):
        self.__fecha = fecha

    def agregar_item(self, producto, cantidad):
        if cantidad <= 0:
            return "La cantidad debe ser mayor a cero."
        item = ItemPedido(producto, cantidad)
        self.__items.append(item)
        return "Agregado: " + producto.get_nombre() + " x" + str(cantidad)

    def calcular_total(self):
        total = 0
        for item in self.__items:
            total += item.calcular_subtotal()
        return total

    def mostrar_factura(self):
      
        print("  PEDIDO #" + self.__numero_pedido + " | Fecha: " + str(self.__fecha))
        print("  Cliente: " + self.__cliente.get_nombre())
        print("  Email: " + self.__cliente.get_email())
        print("  PRODUCTOS:")
        for item in self.__items:
            print(item)
        print("  TOTAL: $" + str(round(self.calcular_total(), 2)))
     

    def __str__(self):
        return "Pedido " + self.__numero_pedido + " | " + self.__cliente.get_nombre() + " | " + str(self.__fecha) + " | Total: $" + str(round(self.calcular_total(), 2))