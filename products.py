from colorama import Fore, Back, init
from tabulate import tabulate
import pandas as pd
import modulo_sql
init()

ancho_nombre = 15
ancho_categoria = 15
ancho_precio = 8

def mensajes_de_error(texto):
    print(Back.RED +  texto + Back.RESET)

def mensajes_de_exito(texto):
    print(Back.GREEN + texto + Back.RESET)

def validar_texto(texto):
    if texto == "":
        return False
    else:
        return True

def validar_numero_entero_positivo(numero):
    if numero.isdigit() and int(numero) > 0:
        return int(numero)
    else:
        mensajes_de_error("Ingrese un dato valido (numero entero positivo)")
        return False

def agregar_productos():
    producto_nuevo = []
    cantidad = 0
    precio = 0
    nombre = ""
    categoria = ""
    #Logica para ingresar nombre
    while True:
        nombre = input("Ingrese el nombre del producto: ")
        if validar_texto(nombre):
            producto_buscado = modulo_sql.buscarProductoXNombre(nombre)
            producto_buscado = len(producto_buscado)
            if producto_buscado == 0:
                break
            elif producto_buscado > 0:
                mensajes_de_error("No se puede repetir el producto")
        else:
            mensajes_de_error("El nombre no puede estar vacio")
        
    #Logica para ingresar categoria
    while True:
        categoria = input("Ingrese la categoria del producto: ")
        if validar_texto(categoria):
            break
        else:
            mensajes_de_error("No puede dejar la categoria vacio")
    #Logica para ingresar descripcion
    while True:
        descripcion = input("Ingrese la descripción del producto: ")
        if validar_texto(descripcion):
            break
        else:
            mensajes_de_error("No puede dejar la descripción vacio")
    #Logica para obtener el precio
    while True:
        precio = input("Ingrese el precio del producto (sin centavos): ")
        precio_validado = validar_numero_entero_positivo(precio)
        if not precio_validado:
            continue
        else:
            break
    #Logica para obtener la cantidad
    while True:
        cantidad = input("Ingrese cantidad del producto (numero entero): ")
        cantidad_validada = validar_numero_entero_positivo(cantidad)
        if not cantidad_validada:
            continue
        else:
            break
    #Agregamos los datos a la lista "producto_nuevo"
    producto_nuevo.append(nombre.lower())
    producto_nuevo.append(descripcion.lower())
    producto_nuevo.append(cantidad_validada)
    producto_nuevo.append(precio_validado)
    producto_nuevo.append(categoria.lower())
    #agregamos a la lista principal el nuevo producto
    modulo_sql.insertarProducto(producto_nuevo)
    #productos.append(producto_nuevo)
    mensajes_de_exito("Producto agregado con exito")

def ver_productos():
    productos = modulo_sql.obtener_productos()
    if len(productos) > 0:
        imprmir_info_formato_tabla(productos)
    else:
        print("La lista esta vacia")

def buscar_producto_x_id():
    productos = modulo_sql.obtener_productos()
    if len(productos) > 0:
        while True:
            id = input("Ingrese el ID del producto a buscar: ")
            id_validado = validar_numero_entero_positivo(id)
            if not id_validado:
                continue
            else:
                break
        producto = modulo_sql.buscarXID(id_validado)
        if len(producto) > 0:
            imprmir_info_formato_tabla(producto)
        else:
            print("Producto no encontrado")

def eliminar_producto_x_id():
    productos = modulo_sql.obtener_productos()
    if len(productos) > 0:
        id = ""
        while True:
            id = input("Ingrese el ID del producto a buscar: ")
            id_validado = validar_numero_entero_positivo(id)
            if not id_validado:
                continue
            else:
                break
        #producto, indice = buscar_producto_x_id(id_validado, productos)
        producto = modulo_sql.buscarXID(id_validado)
        print("producto a eliminar: ", producto)
        if len(producto) > 0:
            modulo_sql.eliminarXID(id)
            imprimir_info_producto(producto)
        else:
            print("Producto no encontrado ID inexistente")
    else:
        print("No hay productos en la lista")

def buscar_por_nombre(nombre, productos):
    for i in range(len(productos)):
        if nombre.lower() == productos[i][0].lower():
            return productos[i], i
    print("Producto no encontrado nombre incorrecto")
    return False, False

def eliminar_producto_x_nombre():
    productos = modulo_sql.obtener_productos()
    if len(productos) > 0:
        nombre = ""
        while True:
            nombre = input("Ingrese el nombre del producto a buscar: ")
            if validar_texto(nombre):
                break
            else:
                mensajes_de_error("El nombre no puede estar vacio")
        producto = modulo_sql.buscarProductoXNombre(nombre)
        if len(producto) > 0:
            modulo_sql.eliminarXNombre(nombre)
            imprimir_info_producto(producto)
        else:
            print("Producto no encontrado nombre incorrecto")
    else:
        print("No hay productos en la lista")

def actualizar_producto_x_ID():
    productos = modulo_sql.obtener_productos()
    if len(productos) > 0:
        while True:
            id = input("Ingrese el ID del producto a buscar: ")
            id_validado = validar_numero_entero_positivo(id)
            if not id_validado:
                continue
            else:
                break
        producto = modulo_sql.buscarXID(id_validado)
        if len(producto) > 0:
            #logica para ingresar nombre
            while True:
                nombre = input("Ingrese el nombre del producto: ")
                if validar_texto(nombre):
                    break
                else:
                    mensajes_de_error("El nombre no puede estar vacio") 
            #Logica para obtener el precio
            while True:
                precio = input("Ingrese el precio del producto (sin centavos): ")
                precio_validado = validar_numero_entero_positivo(precio)
                if not precio_validado:
                    continue
                else:
                    break 
            #Logica para obtener la cantidad
            while True:
                cantidad = input("Ingrese cantidad del producto (numero entero): ")
                cantidad_validada = validar_numero_entero_positivo(cantidad)
                if not cantidad_validada:
                    continue
                else:
                    break  
            modulo_sql.actualizarProductoXID(nombre, precio, cantidad, id)
        else:
            print("Producto no encontrado, ID incorrecto")
    else:
        print("No hay productos en la DB")
        
def reporte_stock():
    while True:
        cantidad = input("Ingrese cantidad mínima para el reporte: ")
        cantidad_validada = validar_numero_entero_positivo(cantidad)
        if not cantidad_validada:
            continue
        else:
            break  
    productos = modulo_sql.obtenerBajoStock(cantidad)
    print("Los productos con bajo stock son:")
    imprmir_info_formato_tabla(productos)

def imprimir_info_producto(producto):
    print("Producto a eliminar encontrado, su informacion es: ")
    print(f"ID: {producto[0][0]}")
    print(f"Nombre: {producto[0][1]}")
    print(f"Categoria: {producto[0][2]}")
    print(f"Precio: {producto[0][3]}")

def imprmir_info_formato_tabla(productos):
    tabla = tabulate(
        productos,
        headers=["ID", "Nombre", "Descripcion", "Cantidad", "Precio", "Categoria"],
        tablefmt="grid"
    )
    print(tabla)

def imprimir_info_formato_lista(productos):
    for i in range(len(productos)): #range(3)
            print(f"ID: {i + 1}")
            print(f"Nombre: {productos[i][0]}")
            print(f"Categoria: {productos[i][1]}")
            print(f"Precio: {productos[i][2]}")
            print("--------------------------------------------------")

def imprimir_con_panda(productos):
    df = pd.DataFrame(productos, columns=['Nombre', 'Categoria', "Precio"])
    print(df)
productos2 = [["agua", "bebida",100],["yerba", "infusion",200]]
#imprimir_con_panda(productos2)