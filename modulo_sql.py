import sqlite3
conexion = sqlite3.connect("inventario.db")
cursor = conexion.cursor()
print("Conexión establecida exitosamente.")
cursor.execute('''
    CREATE TABLE IF NOT EXISTS productos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    descripción TEXT,
    cantidad INTEGER NOT NULL,
    precio REAL NOT NULL,
    categoria TEXT
    )
''')

def obtener_productos():
    cursor.execute('SELECT * FROM productos')
    productos = cursor.fetchall()
    return productos

def insertarProducto(producto):
    cursor.execute('''
        INSERT INTO productos (nombre, descripción, cantidad, precio, categoria)
        VALUES (?, ?, ?, ?, ?)
        ''', (producto[0], producto[1], producto[2], producto[3], producto[4])
    )
    conexion.commit()

def eliminarXID(id):
    cursor.execute('DELETE FROM productos WHERE id = ?', (id,))
    conexion.commit()
    print(cursor)
    if cursor.rowcount > 0:
        print("Producto eliminado correctamente.")
    else:
        print("No se encontró ningún producto con ese ID.")
        
def buscarXID(id):
    cursor.execute('SELECT * FROM productos WHERE id = ?', (id,))
    productos = cursor.fetchall()
    print(productos)
    return productos

def buscarProductoXNombre(nombre):
    cursor.execute('SELECT * FROM productos WHERE nombre = ?', (nombre,))
    productos = cursor.fetchall()
    print(productos)
    return productos

def actualizarProductoXID(nombre, cantidad, precio, id):
    cursor.execute('UPDATE productos SET nombre = ?, cantidad = ?, precio = ?, categoria = ?, descripción = ? WHERE id = ?', (nombre, cantidad, precio, id))
    conexion.commit()
    print("Producto actualizado con éxito.")
    
def obtenerBajoStock(cantidad):
    cursor.execute('SELECT * FROM productos WHERE cantidad <= ? ORDER BY cantidad ASC', (cantidad,))
    productos = cursor.fetchall()
    print(productos)
    return productos