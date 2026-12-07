COL_CODIGO = 0
COL_NOMBRE = 1
COL_STOCK_ACTUAL = 2
COL_STOCK_MINIMO = 3

inventario = [
    ["A001", "Cuaderno argollado", 12, 20],
    ["A002", "Lapicero negro", 50, 40],
    ["A003", "Borrador de nata", 5, 15],
    ["A004", "Resma papel carta", 8, 8],
    ["A005", "Marcador borrable", 3, 10],
    ["A006", "Regla 30 cm", 25, 12],
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_inventario(matriz):
    print("\n" + "=" * 66)
    print("INVENTARIO ACTUAL")
    print("=" * 66)
    print(f"{'Codigo':<8}{'Nombre del articulo':<26}{'Stock actual':>14}{'Stock minimo':>14}")
    print("-" * 66)
    for fila in matriz:
        print(f"{fila[COL_CODIGO]:<8}{fila[COL_NOMBRE]:<26}"
              f"{fila[COL_STOCK_ACTUAL]:>14}{fila[COL_STOCK_MINIMO]:>14}")


def generar_reporte_reabastecimiento(matriz):
    print("\n" + "=" * 66)
    print("REPORTE DE REABASTECIMIENTO")
    print("=" * 66)
    print(f"{'Nombre del articulo':<26}{'Cantidad a pedir':>18}{'Estado':>22}")
    print("-" * 66)
    total_unidades = 0
    articulos_por_pedir = 0
    for fila in matriz:
        cantidad = calcular_cantidad_a_pedir(fila[COL_STOCK_ACTUAL], fila[COL_STOCK_MINIMO])
        if cantidad > 0:
            estado = "Requiere pedido"
            articulos_por_pedir += 1
        else:
            estado = "Stock suficiente"
        total_unidades += cantidad
        print(f"{fila[COL_NOMBRE]:<26}{cantidad:>18}{estado:>22}")
    print("-" * 66)
    print(f"Articulos que requieren pedido: {articulos_por_pedir} de {len(matriz)}")
    print(f"Total de unidades a solicitar: {total_unidades}")
    return total_unidades


def leer_entero_no_negativo(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor.isdigit():
            return int(valor)
        print("  Valor no valido. Ingrese un numero entero mayor o igual a 0.")


def agregar_articulo(matriz):
    print("\nREGISTRAR NUEVO ARTICULO")
    codigo = input("Codigo del articulo: ").strip().upper()
    for fila in matriz:
        if fila[COL_CODIGO] == codigo:
            print("  Ya existe un articulo con ese codigo. No se registro.")
            return
    nombre = input("Nombre del articulo: ").strip()
    if codigo == "" or nombre == "":
        print("  El codigo y el nombre no pueden estar vacios. No se registro.")
        return
    stock_actual = leer_entero_no_negativo("Stock actual: ")
    stock_minimo = leer_entero_no_negativo("Stock minimo requerido: ")
    matriz.append([codigo, nombre, stock_actual, stock_minimo])
    print(f"  Articulo '{nombre}' registrado correctamente.")


def mostrar_menu():
    print("\n" + "=" * 66)
    print("SISTEMA DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 66)
    print("1. Ver inventario actual")
    print("2. Ver reporte de reabastecimiento (cantidad a pedir)")
    print("3. Agregar un articulo")
    print("4. Salir")


def main():
    opcion = ""
    while opcion != "4":
        mostrar_menu()
        opcion = input("Seleccione una opcion (1-4): ").strip()
        if opcion == "1":
            mostrar_inventario(inventario)
        elif opcion == "2":
            generar_reporte_reabastecimiento(inventario)
        elif opcion == "3":
            agregar_articulo(inventario)
        elif opcion == "4":
            print("\nPrograma finalizado. Gracias por usar el sistema.")
        else:
            print("  Opcion no valida. Intente de nuevo.")


if __name__ == "__main__":
    main()
