# ==========================================
# 2. FUNCIONES DE VENTAS Y LÓGICA DE NEGOCIO
# ==========================================
from funciones_interfaz import imprimir_separador
def ingresar_productos():
    """Solicita precios y retorna el subtotal."""
    print("REGISTRO DE VENTAS")
    subtotal = 0.0
    while True:
        entrada = input("Ingrese precio (o 'fin' para terminar): ")
        if entrada == "0" or entrada.lower() == "fin":
            return subtotal
        try:
            precio = float(entrada)
            if precio < 0:
                print("Error: El precio no puede ser negativo.")
            else:
                subtotal += precio
        except ValueError:
            print("Error: Ingrese un número válido o 'fin' para terminar.")

def seleccionar_metodo_pago():
    """Valida y retorna el método de pago."""
    imprimir_separador()
    print("--- Método de pago ---")
    metodo_pago = ""
    while metodo_pago not in ["1", "2"]:
        metodo_pago = input("1. Efectivo\n2. Tarjeta\nOpción: ")
        if metodo_pago not in ["1", "2"]:
            print("Opción inválida. Seleccione 1 o 2.")
    return metodo_pago
        #fin-if
    #fin-while

def calcular_totales(subtotal, metodo_pago):
    """Calcula IVA, descuento y total final."""
    print("Subtotal:", subtotal)
    monto_iva = subtotal * 0.19
    total_iva_cliente = subtotal + monto_iva
    print("Monto IVA:", monto_iva)
    print("Total Cliente (+IVA):", total_iva_cliente)
    total_final_cliente = total_iva_cliente

    if metodo_pago == "1":
        descuento = total_iva_cliente * 0.05
        total_final_cliente -= descuento

        print("Descuento por efectivo (5%):", descuento)
    imprimir_separador()
    print("TOTAL FINAL:", total_final_cliente)
    if total_final_cliente > 15000:
        print("Clasificada como Venta Alta")
    else:
        print("Clasificada como Venta Habitual")
    return total_final_cliente


def procesar_venta():
    """Coordina el proceso completo de una venta."""
    subtotal = ingresar_productos()
    if subtotal == 0:
        print("Venta cancelada (monto $0).")
        return 0.0
    metodo = seleccionar_metodo_pago()
    total_venta = calcular_totales(subtotal, metodo)
    return total_venta