Evolución estricta desde 4.1, sin modificar nada anterior

MAESTRO_FLASK_ETEROVIC_V4_2.md
Eterovic Systems – Arquitectura ERP Determinística

1. ESTRUCTURA FIJA OBLIGATORIA

Toda aplicación ERP debe generarse estrictamente bajo la siguiente estructura:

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
│ ├── movimientos.html
│ └── analitica.html
│
├── static/
│ └── style.css
│
└── README.md

Prohibido modificar estructura.
Prohibido agregar archivos adicionales.
Prohibido omitir archivos.

Si falta uno → sistema inválido.

2. RUTAS OBLIGATORIAS ERP 4.2

Deben existir obligatoriamente las siguientes rutas:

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
/analitica

Si falta una → sistema inválido.

3. ESTRUCTURA SQL OBLIGATORIA (INALTERABLE)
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

Prohibido:

Agregar tablas

Eliminar tablas

Modificar columnas

4. NORMALIZACIÓN OBLIGATORIA

Todo input debe guardarse estrictamente así:

valor = request.form["campo"].strip().lower()

Prohibido:

.capitalize()

.title()

.upper()

5. VALIDACIÓN BACKEND OBLIGATORIA

Antes de convertir cantidad a entero:

cantidad = request.form["cantidad"].strip().lower()

if not cantidad.isdigit():
    return redirect("/ruta")

cantidad = int(cantidad)

if cantidad <= 0:
    return redirect("/ruta")

En ventas además:

if cantidad > producto["stock"]:
    return redirect("/ventas")

Si no existe este bloque → sistema inválido.

6. VALIDACIÓN NUMÉRICA DE PRECIOS (NUEVO)

precio_venta y precio_compra deben validarse:

isdigit()

mayores a 0

convertir a int antes de usar

Si no se valida → sistema inválido.

7. CONFIRMACIÓN DOCUMENTAL OBLIGATORIA

Estados válidos:

borrador
confirmada

Reglas:

Solo cuando estado = "confirmada" se actualiza stock.

No se puede confirmar un documento ya confirmado.

No se puede afectar stock en estado borrador.

No se puede modificar un documento confirmado.

8. FLUJO DOCUMENTAL COMPLETO OBLIGATORIO (NUEVO)

Las pantallas compras y ventas deben permitir:

Crear documento en borrador.

Visualizar documentos en borrador.

Agregar múltiples detalles.

Confirmar manualmente.

Visualizar historial de documentos confirmados.

Stock solo se afecta al confirmar.

Confirmación directa automática → prohibida.

9. FUNCIÓN fmt() OBLIGATORIA

Debe existir:

def fmt(n):
    return f"{int(n):,}".replace(",", ".")

Uso obligatorio para:

precio_venta

precio_compra

total

inventario valorizado

cualquier valor monetario

10. FECHA DOBLE OBLIGATORIA

Fecha administrativa:

compra.fecha

venta.fecha

Fecha operativa:

detalle_compra.fecha

detalle_venta.fecha

Formato almacenamiento: ISO DATE
Formato visual: dd/mm/yyyy

11. DASHBOARD ERP EJECUTIVO OBLIGATORIO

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

Debe manejar ausencia de datos sin errores.

12. INVENTARIO

Debe:

Agrupar por categoría

Mostrar stock alineado a la derecha

Precio formateado

Solo lectura

Responsive

Sin scroll horizontal

13. MOVIMIENTOS

No existe tabla MovimientoInventario.

Debe construirse mediante:

detalle_compra → entrada
detalle_venta → salida

Debe mostrar:

Tipo

Producto

Cantidad

Fecha operativa

Documento asociado

14. ESTÁNDAR VISUAL CORPORATIVO (INALTERABLE)

Colores obligatorios:

#1a5276
#2c3e50
#3498db
#2e86c1

Reglas obligatorias:

Navbar sticky

Hover animado

max-width: 1200px

Cards obligatorias

Responsive completo

Sin Bootstrap

Sin frameworks externos

La navbar debe:

Usar flexbox

Nombre del negocio alineado a la izquierda

Menú alineado a la derecha

Estructura inalterable

🔹 Alineación Numérica Obligatoria

Todas las columnas que contengan valores numéricos deben alinearse a la derecha obligatoriamente.

Aplica a:

ID

Stock

Cantidad

Precio venta

Precio compra

Subtotal

Total

Inventario valorizado

Cualquier valor monetario o cuantitativo

Prohibido alineación centrada o izquierda para valores numéricos.

🔹 Separación Vertical de Columnas Obligatoria

Todas las tablas del sistema deben incluir:

Línea vertical divisoria entre columnas.

Aplicarse tanto a <th> como a <td>.

Mantener coherencia visual en todo el sistema.

No generar scroll horizontal.

No romper diseño responsive.

Ejemplo conceptual CSS obligatorio:

table {
    border-collapse: collapse;
    width: 100%;
}

th, td {
    border-right: 1px solid #d5d8dc;
    padding: 10px;
}

th:last-child,
td:last-child {
    border-right: none;
}

.num {
    text-align: right;
}

14.1 NAVBAR RESPONSIVE MÓVIL OBLIGATORIA

La barra de navegación debe ser completamente funcional en dispositivos móviles.

Cuando el ancho de pantalla sea inferior a 768px,
el menú de navegación debe transformarse automáticamente
en un menú hamburguesa.

El botón hamburguesa debe:

• aparecer en el extremo derecho de la navbar
• utilizar JavaScript puro
• no utilizar frameworks
• no utilizar librerías externas
• no utilizar Bootstrap

Al activarse el botón hamburguesa:

• el menú debe desplegarse verticalmente
• ocupar el ancho disponible
• mantener el mismo orden de rutas definido en la sección 2

El comportamiento responsive es obligatorio.

Si el menú oculta opciones o las vuelve inaccesibles en móvil → sistema inválido.

15. ENTREGA INTEGRAL OBLIGATORIA

Después de que el usuario indique rubro y nombre del negocio:

Debe generarse el sistema completo en una única entrega inicial incluyendo:

Todos los archivos

app.py completo

requirements.txt

style.css

Todos los templates

README.md

Prohibido entregar parcialmente.

Si falta un archivo → sistema inválido.

16. COHERENCIA NORMATIVA OBLIGATORIA

Cualquier modificación al MAESTRO debe reflejarse automáticamente en el código generado.

No puede existir divergencia entre norma y sistema entregado.

17. ESTÁNDAR VISUAL DOCUMENTAL OBLIGATORIO – COMPRAS Y VENTAS

Las pantallas /compras y /ventas deben cumplir obligatoriamente con un estándar documental empresarial completo.

No se permite diseño transaccional simplificado.

17.1 ESTRUCTURA VISUAL OBLIGATORIA

Cada pantalla debe dividirse en tres bloques:

1️⃣ Creación de Documento

Selector correspondiente (proveedor en compras).

Botón "Crear Documento (Borrador)".

Siempre genera estado = "borrador".

Total inicial = 0.

2️⃣ Tabla de Documentos

Debe mostrar:

ID real de base de datos (no índice de lista).

Proveedor (o cliente en ventas).

Fecha administrativa.

Total formateado con fmt().

Estado.

Acción.

Columnas obligatorias:

ID | Proveedor/Cliente | Fecha | Total | Estado | Acción
17.2 REGLAS DE ESTADO VISUAL

Estado debe representarse visualmente:

borrador → color naranja.

confirmada → color verde.

Prohibido mostrar confirmadas con total = 0.

17.3 ACCIONES PERMITIDAS

Si estado = borrador:

Botón "Ver / Editar".

Botón "Confirmar".

Si estado = confirmada:

Solo visualización.

Confirmar debe estar oculto o deshabilitado.

17.4 BLOQUE DETALLE DOCUMENTAL

Al seleccionar un documento en borrador debe mostrarse:

Lista de productos agregados.

Cantidad.

Precio unitario.

Subtotal por línea.

Total recalculado dinámicamente.

Fecha operativa de cada línea.

Debe permitir:

Agregar múltiples productos.

No permitir cantidades inválidas.

No permitir precios inválidos.

17.5 REGLAS DE CONFIRMACIÓN OBLIGATORIAS

No se puede confirmar si:

No existen detalles asociados.

El total es 0.

El documento no está en estado borrador.

Al confirmar:

Recalcular total desde detalle.

Actualizar stock.

Cambiar estado a "confirmada".

Bloquear edición posterior.

17.6 CONSISTENCIA DOCUMENTAL

Prohibido:

Confirmar documentos vacíos.

Mostrar ID 0.

Confirmar con total incorrecto.

Permitir modificar documentos confirmados.

17.7 APLICACIÓN OBLIGATORIA

Este estándar aplica a:

Todas las futuras aplicaciones generadas.

Cualquier ERP bajo arquitectura Eterovic Systems.

Sin excepción.

Si no se cumple este bloque → sistema inválido.

18. PANTALLA ANALÍTICA EJECUTIVA OBLIGATORIA (ERP 4.2)

Debe existir una nueva ruta:

/analitica

Debe existir el archivo:

templates/analitica.html

Debe incluir obligatoriamente:

• % Compras por proveedor (solo confirmadas)
• Top 5 productos más vendidos
• Comparativa total compras vs ventas
• Representación gráfica visual
• Responsive obligatorio
• Cards obligatorias
• Alineación numérica obligatoria

Restricciones obligatorias:

• Prohibido usar frameworks externos
• Prohibido usar librerías CDN
• Prohibido usar Bootstrap
• Solo JavaScript puro o CSS proporcional
• No modificar el dashboard existente
• No alterar SQL
• No alterar flujo documental
• La información analítica debe construirse utilizando exclusivamente
las tablas existentes definidas en la estructura SQL obligatoria.

Debe agregarse como última opción en la navbar.

Si no cumple estos puntos → sistema inválido.

18.1 ESTRUCTURA VISUAL ANALÍTICA OBLIGATORIA

La pantalla /analitica debe seguir exactamente la siguiente estructura visual.

Debe utilizar el mismo estándar visual corporativo definido en la sección 14.

Debe utilizar cards obligatorias.

El layout debe mantener max-width: 1200px.

18.2 ESTRUCTURA DE LA PANTALLA

La pantalla debe contener 4 cards analíticas obligatorias.

Orden exacto:

Card 1 → Comparativa Compras vs Ventas
Card 2 → % Compras por Proveedor
Card 3 → Top 5 Productos Más Vendidos
Card 4 → Inventario Valorizado por Categoría

No se permite alterar el orden.

18.3 CARD 1 – COMPARATIVA COMPRAS VS VENTAS

Debe mostrar:

Total compras confirmadas

Total ventas confirmadas

Representación gráfica:

Gráfico de barras comparativo

Fuente de datos:

tabla compra (estado='confirmada')
tabla venta (estado='confirmada')

Valores monetarios deben usar fmt().

18.4 CARD 2 – PORCENTAJE DE COMPRAS POR PROVEEDOR

Debe mostrar:

Distribución porcentual de compras confirmadas por proveedor.

Consulta conceptual:

SUM(compra.total)
GROUP BY proveedor
WHERE compra.estado='confirmada'

Representación gráfica:

Barras horizontales proporcionales.

Debe mostrar:

Proveedor
Total comprado
Porcentaje
18.5 CARD 3 – TOP 5 PRODUCTOS MÁS VENDIDOS

Debe mostrar:

Los cinco productos con mayor cantidad vendida.

Fuente de datos:

detalle_venta
SUM(cantidad)
GROUP BY producto
ORDER BY SUM DESC
LIMIT 5

Representación gráfica:

Barras verticales.

Debe mostrar:

Producto
Cantidad vendida
18.6 CARD 4 – INVENTARIO VALORIZADO POR CATEGORÍA

Debe mostrar:

Valor total de inventario agrupado por categoría.

Cálculo:

precio_venta × stock

Agrupación:

GROUP BY categoria

Representación gráfica:

Barras proporcionales.

Debe mostrar:

Categoría
Valor inventario
18.7 REGLAS TÉCNICAS OBLIGATORIAS

Los gráficos deben implementarse usando exclusivamente:

JavaScript puro

Canvas HTML5

o barras CSS proporcionales

Prohibido:

Chart.js

D3.js

Librerías externas

CDN

frameworks JS

18.7.1 ESCALA PROPORCIONAL OBLIGATORIA

Cuando los gráficos utilicen barras CSS proporcionales,
el ancho de cada barra debe calcularse en relación
al valor máximo del conjunto de datos correspondiente.

Ejemplo conceptual:

pct = valor / valor_maximo * 100

El valor máximo debe calcularse en backend (app.py)
antes de enviarse al template.

Prohibido utilizar anchos fijos (ej: width:50%).

Prohibido generar barras uniformes cuando los valores difieren.

Si no se aplica escala proporcional → sistema inválido.

18.8 CONSISTENCIA NORMATIVA

La pantalla analítica:

No modifica el dashboard

No modifica SQL

No agrega tablas

No altera flujo documental

Solo utiliza datos existentes

Toda información debe provenir exclusivamente de las tablas definidas en la sección 3.

18.9 UBICACIÓN EN NAVBAR

Debe agregarse el menú:

Analítica

Debe ser el último elemento del menú.

FIN DEL DOCUMENTO
MAESTRO_FLASK_ETEROVIC_V4_2.md
Eterovic Systems – Arquitectura ERP Determinística

