from flask import Flask, jsonify
from flask_cors import CORS
import subprocess
import os
import sys

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

scripts = {
    "mutex":"mutex.py",
    "semaforo":"semaforo.py",
    "productor":"productor_consumidor.py",
    "lectores":"lectores_escritores.py",
    "barrera":"barrera.py",
    "rendimiento":"comparacion_rendimiento.py"
}


def ejecutar(script):
    try:
        ruta=os.path.join(BASE_DIR,script)

        resultado = subprocess.run(
            [sys.executable,ruta],
            capture_output=True,
            text=True,
            timeout=120
        )

        return {
            "output":resultado.stdout,
            "error":resultado.stderr
        }

    except Exception as e:
        return {
            "output":"",
            "error":str(e)
        }


@app.route("/")
def home():
    return "Backend OK"


@app.route("/run/<nombre>")
def run(nombre):

    if nombre not in scripts:
        return jsonify({"error":"No existe script"})

    return jsonify(
        ejecutar(
            scripts[nombre]
        )
    )


if __name__=="__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )