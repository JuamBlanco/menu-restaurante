"""MENU Y PEDIDOS,CONTROL VENTAS DE UN RESTAURANTE."""
"""Nombre del estudiante : Juan MIguel Blanco Diaz """
"""Grupo Numero : 213022A_22_66"""
"""Codidigo Fuente: Autoria Propia"""
"""Programa : Ingenieria en Inteligencia Artificial y Ciencia de Datos"""
"""==============================================================================
FUNCIONALIDADES Y REQUISITOS DE DESARROLLO DEL PROGRAMA
==============================================================================
Matriz: Crear una matriz con al menos 6 productos pertenecientes a diferentes
categorías.
Módulos:
Implementar una función que calcule el precio final de un producto.
Lógica de negocio:
Aplicar un 15 % de descuento a los productos que cumplan ambas
condiciones:
a) Pertenecer a una categoría objetivo previamente definida.
b) Tener un precio base mayor a un umbral establecido.
Salida:
Mostrar el nombre del producto, su precio base y el precio final
luego de aplicar la promoción (si corresponde).
=============================================================================="""


menu = [
    ["Hamburguesa clásica", "Plato fuerte", 25000],
    ["Pizza personal", "Plato fuerte", 22000],
    ["Ensalada César", "Entrada", 16000],
    ["Papas fritas", "Acompañamiento", 9000],
    ["Limonada", "Bebida", 7000],
    ["Torta de chocolate", "Postre", 12000],
]

CATEGORIA_OBJETIVO = "Plato fuerte"
UMBRAL_PRECIO = 20000
DESCUENTO = 0.15


def formatear_precio(valor):
    return "${:,.2f}".format(valor).replace(",", "X").replace(".", ",").replace("X", ".")


def calcular_precio_final(producto, categoria_objetivo, umbral):
    _, categoria, precio_base = producto

    if categoria == categoria_objetivo and precio_base > umbral:
        return round(precio_base * (1 - DESCUENTO), 2)
    elif categoria == categoria_objetivo:
        return precio_base
    else:
        return precio_base


def leer_si_no(mensaje):
    while True:
        respuesta = input(mensaje).strip().lower()

        if respuesta in ("s", "si", "sí"):
            return True
        elif respuesta in ("n", "no"):
            return False
        else:
            print("Opción inválida. Responda sí (s) o no (n).")


def seleccionar_producto():
    while True:
        print("\n========= MENÚ =========")
        indice = 0
        while indice < len(menu):
            nombre, categoria, precio = menu[indice]
            print(
                "{}. {} ({}) - {}".format(
                    indice + 1, nombre, categoria, formatear_precio(precio)
                )
            )
            indice += 1
        print("0. Finalizar pedido")

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Error: ingrese un número válido.")
            continue

        if opcion == 0:
            return None
        elif 1 <= opcion <= len(menu):
            return menu[opcion - 1]
        else:
            print("Error: seleccione una opción del menú.")


def leer_cantidad():
    while True:
        try:
            cantidad = int(input("Cantidad: "))
        except ValueError:
            print("Error: ingrese una cantidad correcta.")
            continue

        if cantidad > 0:
            return cantidad
        else:
            print("Error: la cantidad debe ser mayor que cero.")


def crear_pedido(numero_pedido):
    while True:
        cliente = input("Nombre del cliente: ").strip()
        if cliente:
            break
        else:
            print("Error: el nombre del cliente no puede estar vacío.")

    detalles = []
    while True:
        producto = seleccionar_producto()
        if producto is None:
            if detalles:
                break
            else:
                print("El pedido debe tener al menos un producto.")
                continue

        cantidad = leer_cantidad()
        precio_base = producto[2]
        precio_final = calcular_precio_final(
            producto, CATEGORIA_OBJETIVO, UMBRAL_PRECIO
        )
        detalles.append(
            {
                "producto": producto,
                "cantidad": cantidad,
                "precio_base": precio_base,
                "precio_final": precio_final,
            }
        )

        print(
            "Agregado: {} x {} = {}".format(
                producto[0],
                cantidad,
                formatear_precio(precio_final * cantidad),
            )
        )

        if not leer_si_no("¿Desea agregar otro producto a este pedido? (s/n): "):
            break

    subtotal = sum(detalle["precio_base"] * detalle["cantidad"] for detalle in detalles)
    total = sum(detalle["precio_final"] * detalle["cantidad"] for detalle in detalles)

    return {
        "numero": numero_pedido,
        "cliente": cliente,
        "detalles": detalles,
        "subtotal": subtotal,
        "descuento": subtotal - total,
        "total": total,
    }


def mostrar_pedido(pedido):
    print("\n========== PEDIDO #{} ==========".format(pedido["numero"]))
    print("Cliente: {}".format(pedido["cliente"]))
    for detalle in pedido["detalles"]:
        producto = detalle["producto"]
        cantidad = detalle["cantidad"]
        print(
            "{} x {} | Unitario: {} | Total: {}".format(
                producto[0],
                cantidad,
                formatear_precio(detalle["precio_final"]),
                formatear_precio(detalle["precio_final"] * cantidad),
            )
        )
    print("Subtotal: {}".format(formatear_precio(pedido["subtotal"])))
    print("Descuentos: {}".format(formatear_precio(pedido["descuento"])))
    print("Total del pedido: {}".format(formatear_precio(pedido["total"])))


def mostrar_resumen_ventas(pedidos):
    print("\n========== RESUMEN DE VENTAS ==========")
    for pedido in pedidos:
        print(
            "Pedido #{} | Cliente: {} | Total: {}".format(
                pedido["numero"],
                pedido["cliente"],
                formatear_precio(pedido["total"]),
            )
        )

    subtotal_dia = sum(pedido["subtotal"] for pedido in pedidos)
    descuento_dia = sum(pedido["descuento"] for pedido in pedidos)
    total_dia = sum(pedido["total"] for pedido in pedidos)
    print("Pedidos registrados: {}".format(len(pedidos)))
    print("Subtotal del día: {}".format(formatear_precio(subtotal_dia)))
    print("Descuentos del día: {}".format(formatear_precio(descuento_dia)))
    print("Total de ventas del día: {}".format(formatear_precio(total_dia)))


def registrar_ventas_del_dia():
    pedidos = []
    while True:
        pedido = crear_pedido(len(pedidos) + 1)
        pedidos.append(pedido)
        mostrar_pedido(pedido)

        if not leer_si_no("¿Desea registrar otro pedido? (s/n): "):
            break

    mostrar_resumen_ventas(pedidos)


if __name__ == "__main__":
    registrar_ventas_del_dia()
