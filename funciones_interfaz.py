# ==========================================
# 1. FUNCIONES DE APOYO A LA INTERFAZ
# ==========================================

def imprimir_separador():
    """Imprime una línea divisoria."""
    print("-" * 30)


def mostrar_menu():
    """Muestra las opciones principales."""
    imprimir_separador()
    print("MENÚ PRINCIPAL - SABOR URBANO")
    print("1. Registrar Venta")
    print("2. Ver total acumulado del día")
    print("3. Cerrar caja y salir")

    return input("Ingrese opción: ")