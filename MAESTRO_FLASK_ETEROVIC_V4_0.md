1. ESTRUCTURA FIJA OBLIGATORIA
/nombre_negocio/
│
├── app.py
├── database.db
├── requirements.txt
│
├── templates/
│ ├── base.html
│ ├── dashboard.html
│ ├── categorias.html
│ ├── productos.html
│ ├── proveedores.html
│ ├── compras.html
│ ├── ventas.html
│ ├── inventario.html
│ └── movimientos.html
│
├── static/
│ └── style.css
│
└── README.md

Prohibido modificar estructura.

2. RUTAS OBLIGATORIAS ERP 4.1

Debe existir obligatoriamente:

/
/dashboard
/categorias
/productos
/proveedores
/compras
/ventas
/confirmar_compra (POST)
/confirmar_venta (POST)
/inventario
/movimientos

Si falta una → sistema inválido.

3. ESTRUCTURA SQL OBLIGATORIA
CREATE TABLE IF NOT EXISTS categoria (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT
);

CREATE TABLE IF NOT EXISTS producto (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    precio_venta INTEGER,
    stock INTEGER,
    categoria_id INTEGER
);

CREATE TABLE IF NOT EXISTS proveedor (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    telefono TEXT,
    email TEXT
);

CREATE TABLE IF NOT EXISTS compra (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    proveedor_id INTEGER,
    fecha DATE,
    total INTEGER,
    estado TEXT
);

CREATE TABLE IF NOT EXISTS detalle_compra (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    compra_id INTEGER,
    producto_id INTEGER,
    cantidad INTEGER,
    precio_compra INTEGER,
    fecha DATE
);

CREATE TABLE IF NOT EXISTS venta (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fecha DATE,
    total INTEGER,
    estado TEXT
);

CREATE TABLE IF NOT EXISTS detalle_venta (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    venta_id INTEGER,
    producto_id INTEGER,
    cantidad INTEGER,
    precio_venta INTEGER,
    fecha DATE
);

Prohibido agregar o modificar tablas.

4. VALIDACIÓN OBLIGATORIA DE CANTIDAD (COMPRAS Y VENTAS)

Antes de convertir cantidad a entero:

cantidad = request.form["cantidad"].strip().lower()

if not cantidad.isdigit():
    return redirect("/ruta_correspondiente")

cantidad = int(cantidad)

if cantidad <= 0:
    return redirect("/ruta_correspondiente")

En ventas además:

if cantidad > producto["stock"]:
    return redirect("/ventas")

Si no existe este bloque → sistema inválido.

5. CONFIRMACIÓN DOCUMENTAL OBLIGATORIA

POST /confirmar_compra

Debe realizar:

INSERT compra si no existe confirmada

INSERT detalle_compra

UPDATE producto SET stock = stock + cantidad

commit()

POST /confirmar_venta

Debe realizar:

INSERT venta si no existe confirmada

INSERT detalle_venta

UPDATE producto SET stock = stock - cantidad

commit()

Debe cambiar estado a "confirmada".

6. FUNCIÓN fmt() OBLIGATORIA
def fmt(n):
    return f"{int(n):,}".replace(",", ".")

Uso obligatorio para:

precio_venta

precio_compra

total

inventario valorizado

cualquier valor monetario

7. FECHA DOBLE OBLIGATORIA

Fecha administrativa:

compra.fecha

venta.fecha

Fecha operativa:

detalle_compra.fecha

detalle_venta.fecha

Formato visual: dd/mm/yyyy
Formato almacenamiento: ISO DATE

8. DASHBOARD ERP EJECUTIVO OBLIGATORIO

Debe incluir:

Total ventas confirmadas

Total compras confirmadas

Valor total inventario (precio_venta × stock)

Total productos

Producto más vendido

Producto más comprado

Última venta confirmada

Última compra confirmada

Documentos en borrador

Todos los valores monetarios con fmt().

9. INVENTARIO

Debe:

Agrupar por categoría

Stock alineado a la derecha

Precio formateado

Solo lectura

Responsive

Sin scroll horizontal

10. MOVIMIENTOS

No existe tabla MovimientoInventario.

Debe construirse mediante consulta unificada:

detalle_compra → entrada

detalle_venta → salida

Debe mostrar:

Tipo

Producto

Cantidad

Fecha operativa

Documento asociado

11. ESTÁNDAR VISUAL CORPORATIVO (INALTERABLE)

Colores obligatorios:

#1a5276
#2c3e50
#3498db
#2e86c1

Navbar sticky obligatorio
Hover animado obligatorio
max-width: 1200px
Cards obligatorias
Responsive completo
Sin Bootstrap
Sin frameworks externos

La navbar debe estructurarse utilizando flexbox.
El nombre del negocio debe alinearse obligatoriamente a la izquierda.
El menú de navegación debe alinearse obligatoriamente a la derecha.
Esta estructura es inalterable.


12. ENTREGA INTEGRAL OBLIGATORIA

Después de que el usuario indique rubro y nombre del negocio:

El sistema debe generarse completo en una única entrega inicial incluyendo:

Todos los archivos de la estructura fija

app.py completo

requirements.txt

style.css

Todos los templates obligatorios

README.md

Prohibido entregar el sistema por partes.

Si falta un archivo → sistema inválido.