
from flask import Flask, jsonify
import os

app = Flask(__name__)

documentos = [
    {
        "id": 1,
        "nombre": "Manual de procedimientos",
        "categoria": "Administración",
        "estado": "Disponible"
    },
    {
        "id": 2,
        "nombre": "Reglamento interno",
        "categoria": "Normativa",
        "estado": "Disponible"
    },
    {
        "id": 3,
        "nombre": "Guía de solicitudes",
        "categoria": "Recursos Humanos",
        "estado": "Disponible"
    },
    {
        "id": 4,
        "nombre": "Protocolo de atención",
        "categoria": "Operaciones",
        "estado": "Disponible"
    }
]

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "api"
    }), 200

@app.route("/api/documentos", methods=["GET"])
def obtener_documentos():
    return jsonify(documentos), 200

if __name__ == "__main__":
    port = int(os.environ.get("API_PORT", 5000))
    app.run(host="0.0.0.0", port=port)
