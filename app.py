"""API y página web del simulador PrestaFácil."""

from flask import Flask, jsonify, render_template, request

from prestamo import validar_monto

app = Flask(__name__)


@app.get("/")
def inicio():
    """Muestra el formulario accesible."""
    return render_template("index.html")


@app.get("/salud")
def salud():
    """Permite comprobar que el servicio está activo."""
    return jsonify(estado="ok")


@app.post("/api/prestamos/validar")
def validar():
    """Valida el monto enviado en formato JSON."""
    datos = request.get_json(silent=True)
    monto = datos.get("monto") if isinstance(datos, dict) else None
    valido, mensaje = validar_monto(monto)
    return jsonify(valido=valido, mensaje=mensaje), 200 if valido else 400


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
