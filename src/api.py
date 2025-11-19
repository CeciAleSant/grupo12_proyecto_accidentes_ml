from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

# Cargar modelo al iniciar
model = joblib.load("modelo_accidentes.pkl")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    # Espera llaves: edad, experiencia, epp, tarea_riesgo, exposicion, turno
    try:
        features = [
            data["edad"],
            data["experiencia"],
            data["epp"],
            data["tarea_riesgo"],
            data["exposicion"],
            data["turno"]
        ]
    except KeyError as e:
        return jsonify({"error": f"Falta campo: {str(e)}"}), 400

    X = np.array(features).reshape(1, -1)
    proba = model.predict_proba(X)[0, 1]
    pred = int(proba >= 0.5)

    return jsonify({
        "probabilidad_accidente": float(round(proba, 4)),
        "riesgo_alto": bool(pred)
    })

@app.route("/", methods=["GET"])
def health():
    return jsonify({"status": "ok", "message": "API de riesgo de accidentes funcionando"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)