pantalla /compras del ERP
-------------------------

📌 ¿Qué es esta pantalla?
Esta es la pantalla de Compras.
Sirve para registrar compras a proveedores, pero con un sistema documental profesional:
    Primero se crea un documento en borrador
    Luego se agregan productos
    Finalmente se confirma
    Recién ahí se actualiza el stock
⚠️ El stock NO se mueve hasta confirmar.

🔵 PASO 1 — Crear Documento (Borrador)
Arriba seleccionás un proveedor y hacés clic en:
👉 Crear Documento (Borrador)
¿Qué hace el sistema?
    Crea un registro en la tabla compra
    Estado = "borrador"
    Total = 0
    Fecha administrativa = hoy
    Todavía NO afecta stock

Ahora aparece en la tabla:

| ID | Proveedor | Fecha | Total | Estado | Acción |

Con estado borrador (en naranja).

🟡 PASO 2 — Agregar Productos
Debajo del documento en borrador aparece el bloque:
Agregar Producto
Campos:
    Producto (select)
    Cantidad
    Precio Compra
    Botón Agregar

Cuando presionás Agregar:
El sistema valida en backend:
    ✔ Cantidad sea número
    ✔ Cantidad > 0
    ✔ Precio sea número
    ✔ Precio > 0
    ✔ Documento esté en borrador

Si todo está correcto:
    Se guarda en detalle_compra
    Se guarda fecha operativa (fecha del detalle)
    NO se actualiza stock todavía
    NO se actualiza total todavía
Después lo ves en la tabla "Detalle":

| Producto | Cantidad | Precio | Subtotal | Fecha |

El subtotal se calcula dinámicamente:

    cantidad × precio_compra

Podés agregar múltiples productos.

🔴 PASO 3 — Confirmar Compra
Cuando terminaste de cargar productos:
👉 Presionás Confirmar
El sistema hace:
1. Verifica que:
    El documento exista
    Estado sea "borrador"
    Tenga al menos un detalle
2. Recalcula el total sumando:
    cantidad × precio_compra
3. Actualiza stock:

        producto.stock += cantidad

4. Cambia estado a:

        confirmada

Ahora:
    El total ya no es 0
    El estado cambia a verde
    El botón Confirmar desaparece
    Ya no se puede editar

🟢 ¿Qué pasa después?
Una vez confirmada:
    El stock del producto aumenta
    Se refleja en:
        Productos
        Inventario
        Movimientos (como Entrada)
        Dashboard (total compras confirmadas)

📊 ¿Por qué funciona así?
Porque el sistema está diseñado con lógica documental profesional:

| Estado     | ¿Afecta stock? |
| ---------- | -------------- |
| borrador   | ❌ No           |
| confirmada | ✅ Sí           |

Esto evita errores y mantiene control contable.

🧠 Resumen Visual del Flujo
Crear documento →
Agregar productos →
Revisar detalle →
Confirmar →
Actualizar stock →
Bloquear documento

Cuando registrás una compra, las tablas afectadas dependen del momento del flujo.

🟡 1️⃣ Cuando CREÁS el documento (borrador)
Al hacer:
👉 Crear Documento (Borrador)
Se afecta solamente:
    📌 Tabla: compra
Se inserta un registro:

    compra
      - id
      - proveedor_id
      - fecha
      - total = 0
      - estado = "borrador"
  
❗ No se toca stock
❗ No se toca producto
❗ No se toca detalle todavía

🟡 2️⃣ Cuando AGREGÁS productos al borrador
Al presionar Agregar producto:
Se afecta:
📌 Tabla: detalle_compra
Se inserta un registro:

    detalle_compra
      - compra_id
      - producto_id
      - cantidad
      - precio_compra
      - fecha (operativa)
  
⚠️ Todavía NO se actualiza:
    compra.total
    producto.stock
El documento sigue en borrador.

🔴 3️⃣ Cuando CONFIRMÁS la compra
Aquí ocurre lo importante.
Se afectan DOS tablas:
📌 Tabla: producto
Por cada línea del detalle:

    stock = stock + cantidad
    producto.stock += detalle_compra.cantidad

📌 Tabla: compra
Se actualiza:

    total = suma(cantidad × precio_compra)
    estado = "confirmada"

📊 Resumen Técnico

| Momento          | Tabla afectada   | Qué cambia                       |
| ---------------- | ---------------- | -------------------------------- |
| Crear documento  | `compra`         | Nuevo registro en borrador       |
| Agregar producto | `detalle_compra` | Nueva línea de detalle           |
| Confirmar        | `producto`       | Aumenta stock                    |
| Confirmar        | `compra`         | Se calcula total y cambia estado |

❗ Qué NO se afecta nunca
    No se modifica producto.precio_venta
    No se modifica venta
    No se modifica detalle_venta
    No existe tabla de movimientos (se construye dinámicamente)

🧠 En términos contables
La compra:
1. Se registra documentalmente
2. Se detalla
3. Se valida
4. Recién al confirmar impacta inventario

Esto evita:
    Inflar stock por error
    Confirmar compras vacías
    Modificar documentos ya cerrados

lo mismo pero para ventas, que es un poco más delicado porque valida stock antes 
de confirmar.
---------------------------------------------------------------------------------------------------------------------

📌 1️⃣ Qué estás viendo ahora
Estado actual de la pantalla:
    No hay documentos creados todavía.
    Solo aparece el botón:
👉 Crear Documento (Borrador)
La tabla está vacía porque no existe ninguna venta aún.

🟢 2️⃣ Paso 1 — Crear Documento
Cuando presionás:
Crear Documento (Borrador)
El sistema hace:
Inserta en la tabla venta:

    venta
      - id (autoincremental)
      - fecha = hoy
      - total = 0
      - estado = "borrador"
  
Todavía:
    ❌ No afecta stock
    ❌ No hay detalles
    ❌ No impacta dashboard

🟡 3️⃣ Qué aparece después de crear uno
Cuando lo crees, vas a ver algo así:

    | ID | Fecha | Total | Estado | Acción |

Estado = borrador (naranja)
Total = 0
Botón Confirmar habilitado

Y debajo aparecerá el bloque:
Agregar Producto

🟡 4️⃣ Agregar productos a la venta
Campos:
    Producto (con stock visible)
    Cantidad
    Precio Venta
    Agregar

Cuando presionás Agregar, el backend valida:
✔ Cantidad sea número
✔ Cantidad > 0
✔ Precio sea número
✔ Precio > 0
✔ Que exista stock suficiente
✔ Que el documento esté en borrador

Si la cantidad es mayor que el stock:
👉 Te redirige y NO deja agregar.
Si todo está correcto:
Se inserta en:

    detalle_venta
      - venta_id
      - producto_id
      - cantidad
      - precio_venta
      - fecha
  
🔴 5️⃣ Confirmar Venta (Momento crítico)
Cuando presionás Confirmar:
El sistema:
1. Verifica que el documento esté en borrador
2. Verifica que tenga detalles
3. Revalida stock línea por línea
4. Calcula el total
5. Actualiza stock:

    stock = stock - cantidad

6. Cambia estado a:

    confirmada

📊 Tablas afectadas al confirmar

| Tabla    | Qué cambia                                    |
| -------- | --------------------------------------------- |
| producto | stock disminuye                               |
| venta    | total se actualiza y estado pasa a confirmada |

⚠️ Diferencia clave con Compras
En compras:
    stock aumenta
En ventas:
    stock disminuye

Y además ventas valida stock antes de permitir agregar.

🧠 Flujo Profesional
Crear →
Agregar productos →
Revisar detalle →
Confirmar →
Actualizar stock →
Bloquear documento

Obs:

El precio_venta ya está definido en la tabla producto,
pero en la pantalla de ventas se vuelve a pedir manualmente.

📌 Entonces… ¿es un error?
No es un error técnico.
Es una decisión de diseño documental.

Pero vamos a analizarlo profesionalmente.

🔍 Cómo está hoy el sistema
En producto tenés:

    producto
      - nombre
      - precio_venta
      - stock

Y en detalle_venta se guarda:

    detalle_venta
      - venta_id
      - producto_id
      - cantidad
      - precio_venta   ← este se vuelve a ingresar

Eso significa que el precio queda “congelado” en el momento de la venta.

🧠 ¿Por qué se vuelve a pedir el precio?
Porque en sistemas reales:
    Podés hacer descuentos
    Podés vender a precio especial
    Podés cambiar el precio manualmente
    El precio del producto puede cambiar mañana
Si NO guardás el precio en el detalle, pasaría esto:
    Si cambiás el precio del producto mañana…
    👉 Todas las ventas históricas cambiarían su valor.
    Eso sería gravísimo contablemente.