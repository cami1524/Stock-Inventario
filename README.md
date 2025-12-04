# 📦 Sistema de Inventario en Python

Este proyecto es un **sistema de gestión de inventario** desarrollado en **Python** utilizando **SQLite** como base de datos.  
Permite administrar productos de manera sencilla desde la consola, con opciones para agregar, buscar, eliminar y actualizar registros.

---

## 🚀 Funcionalidades principales

- **Agregar producto**: Permite ingresar nombre, categoría, precio y cantidad de un nuevo producto.
- **Ver productos**: Muestra todos los productos en formato tabla.
- **Eliminar producto por ID**: Borra un producto de la base de datos utilizando su identificador único.
- **Eliminar producto por nombre**: Borra un producto buscando por su nombre.
- **Buscar producto por ID**: Localiza un producto específico mediante su ID.
- **Buscar producto por nombre**: Localiza un producto específico mediante su nombre.
- **Actualizar producto por ID**: Modifica los datos de un producto existente.
- **Reporte de bajo stock** *(pendiente de implementación)*: Generará un informe de productos con cantidades bajas.
- **Salir**: Cierra la conexión con la base de datos y finaliza el programa.

---

## 🛠️ Tecnologías utilizadas

- **Python 3**
- **SQLite3** (base de datos embebida)
- **Colorama** (para mensajes en colores en la consola)
- **Tabulate** (para mostrar tablas con formato)
- **Pandas** (para reportes y visualización de datos)

---

## 📂 Estructura del proyecto
inventario/ │── products.py        
# Lógica principal de gestión de productos │── modulo_sql.py      
# Conexión y operaciones con la base de datos SQLite │── main.py            
# Menú principal y flujo del programa │── productos.db       
# Base de datos SQLite (se genera automáticamente) │── README.md          
# Documentación del proyecto

---

## ▶️ Ejecución
1. Clonar el repositorio:
   ```bash
   git clone https://github.com/tuusuario/inventario.git
   cd inventario
- Instalar dependencias:
  pip install colorama tabulate pandas

- Ejecutar el programa:
  python main.py

📊 Ejemplo de uso
--- MENÚ PRINCIPAL ---
1. Agregar producto
2. Ver productos
3. Eliminar producto por ID
4. Eliminar producto por nombre
5. Buscar producto por ID
6. Buscar producto por nombre
7. Actualizar producto por ID
8. Reporte de bajo stock
9. Salir
  
