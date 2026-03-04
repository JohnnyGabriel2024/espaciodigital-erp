from flask import Flask, render_template

app = Flask(__name__)

def fmt(n):
    return f"{int(n):,}".replace(",", ".")

@app.context_processor
def inject_fmt():
    return dict(fmt=fmt)

@app.route("/")
def factura():
    venta = {
        "id": 1,
        "fecha": "27/01/2026",
        "estado": "confirmada"
    }

    detalles = [
        {"nombre": "pastillas de freno delanteras", "cantidad": 2, "precio_venta": 25000},
        {"nombre": "disco de freno ventilado", "cantidad": 1, "precio_venta": 48000},
        {"nombre": "liquido de frenos dot4", "cantidad": 3, "precio_venta": 8000}
    ]

    return render_template(
        "factura.html",
        venta=venta,
        detalles=detalles,
        nombre_negocio="Bodega MotorStock"
    )

if __name__ == "__main__":
    app.run(debug=True)


