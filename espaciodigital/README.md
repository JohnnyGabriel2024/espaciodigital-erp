ERP Comercial – Espacio Digital
Arquitectura: Eterovic Systems ERP 4.1

Instalación:

1. Crear entorno virtual
2. pip install -r requirements.txt
3. python app.py

Acceder a:
http://127.0.0.1:5000

El sistema cumple:
✔ Confirmación documental
✔ Validación backend
✔ Dashboard ejecutivo
✔ Inventario valorizado
✔ Movimientos automáticos
✔ Arquitectura inalterable

# ESPACIO DIGITAL – ERP COMERCIAL 4.1

Sistema ERP desarrollado bajo arquitectura determinística Eterovic Systems.

Rubro:
Compra a proveedores de artículos electrónicos para venta al público.

Tecnología:
- Python 3
- Flask 3.0.0
- SQLite
- HTML5
- CSS3
- Sin frameworks externos

---

## INSTALACIÓN

1. Crear entorno virtual (opcional)

2. Instalar dependencias:

pip install -r requirements.txt

3. Ejecutar:

python app.py

4. Abrir navegador:

http://127.0.0.1:5000

---

## ESTRUCTURA DEL SISTEMA

/espacio_digital/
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

---

## CARACTERÍSTICAS PRINCIPALES

- Gestión de categorías
- Gestión de productos
- Gestión de proveedores
- Compras con estado borrador / confirmada
- Ventas con validación estricta de stock
- Confirmación documental manual
- Stock se actualiza solo al confirmar
- Inventario valorizado
- Movimientos construidos desde detalle
- Dashboard ejecutivo completo
- Validación backend obligatoria
- Normalización estricta de inputs
- Control de modificación de documentos confirmados

---

## REGLAS DOCUMENTALES

Estados válidos:

- borrador
- confirmada

Reglas:

- No se puede confirmar documento vacío
- No se puede confirmar documento ya confirmado
- No se puede modificar documento confirmado
- El total se recalcula al confirmar
- El stock se actualiza solo al confirmar

---

## ESTÁNDAR VISUAL

Colores corporativos:

- #1a5276
- #2c3e50
- #3498db
- #2e86c1

Características:

- Navbar sticky
- Flexbox
- Cards obligatorias
- Alineación numérica a la derecha
- Separación vertical de columnas
- Responsive
- Sin Bootstrap

---

## DASHBOARD EJECUTIVO

Incluye:

- Total ventas confirmadas
- Total compras confirmadas
- Valor total inventario
- Total productos
- Producto más vendido
- Producto más comprado
- Última venta confirmada
- Última compra confirmada
- Documentos en borrador

---

Sistema generado bajo MAESTRO_FLASK_ETEROVIC_V4_1.md
Eterovic Systems – Arquitectura ERP Determinística