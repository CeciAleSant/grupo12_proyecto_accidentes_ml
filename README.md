# Predicción de Riesgo de Accidentes Laborales (Proyecto ACIF104)

Este repositorio contiene el código y los datos asociados al proyecto
**"Predicción del Riesgo de Accidentes Laborales en Empresas Chilenas utilizando Técnicas de Aprendizaje Automático"**.

## Estructura del repositorio

- `data/accidentes_sintetico.csv`: dataset sintético utilizado para el entrenamiento.
- `src/train_model.py`: script para entrenar el modelo de Random Forest y guardar el pipeline en `modelo_accidentes.pkl`.
- `src/api.py`: API REST en Flask que expone un endpoint `/predict` para obtener la probabilidad de accidente.
- `frontend/index.html`: interfaz muy simple para consumir la API desde un navegador.
- `modelo_accidentes.pkl`: archivo generado después de entrenar el modelo (no se incluye por defecto, se crea al ejecutar `train_model.py`).
- `requirements.txt`: librerías necesarias para ejecutar el proyecto.

## Requisitos

- Python 3.9+
- pip

## Instalación

```bash
git clone <URL_DE_TU_REPOSITORIO>
cd <CARPETA_DEL_REPOSITORIO>
pip install -r requirements.txt
```

## Entrenamiento del modelo

```bash
cd src
python train_model.py
```

Esto generará el archivo `../modelo_accidentes.pkl`.

## Ejecutar la API

```bash
cd src
python api.py
```

La API quedará disponible en `http://localhost:5000`.

## Uso del frontend

1. Asegúrate de que la API Flask está corriendo.
2. Abre `frontend/index.html` en tu navegador.
3. Ingresa los datos de un trabajador y presiona "Calcular riesgo".
4. Se mostrará la probabilidad de accidente y si se considera riesgo alto.

## Notas

- El dataset es sintético y fue diseñado sólo para fines académicos.
- En un entorno real se recomienda utilizar datos anonimizados y cumplir con la normativa vigente en Chile (Ley 16.744 y protección de datos).