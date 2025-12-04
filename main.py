import products
import modulo_sql

#productos = [["agua", "bebida",100],["yerba", "infusion",200]]

def imprimir_menu():
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Agregar producto")
    print("2. Ver productos")
    print("3. Eliminar producto por ID")
    print("4. Eliminar producto por nombre")
    print("5. Buscar producto por ID")
    print("6. Actualizar producto por ID")
    print("7. Reporte de bajo stock")
    print("8. Salir")

def menu():
    while True:
        imprimir_menu()
        eleccion = input("Elija una opcion: ")
        if eleccion.isdigit():
            match eleccion:
                case "1":
                    products.agregar_productos()
                case "2":
                    products.ver_productos()
                case "3":
                    products.eliminar_producto_x_id()
                case "4":
                    products.eliminar_producto_x_nombre()
                case "5":
                    products.buscar_producto_x_id()
                case "6":
                    products.actualizar_producto_x_ID()
                case "7":
                    products.reporte_stock()
                case "8":
                    modulo_sql.conexion.close()
                    break 
                case _:
                    print("Opcion incorrecta")
        else:
            print("Ingrese una opcion valida")

menu()