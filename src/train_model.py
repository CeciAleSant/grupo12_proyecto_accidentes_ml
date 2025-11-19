import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report
import joblib

def main():
    # Cargar datos
    df = pd.read_csv("../data/accidentes_sintetico.csv")
    X = df.drop("accidente", axis=1)
    y = df["accidente"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )

    # Pipeline con escalado + RandomForest
    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("model", RandomForestClassifier(
            n_estimators=200,
            max_depth=None,
            random_state=42
        ))
    ])

    pipe.fit(X_train, y_train)
    y_pred = pipe.predict(X_test)
    print("=== Classification report (RandomForest) ===")
    print(classification_report(y_test, y_pred))

    # Guardar modelo entrenado
    joblib.dump(pipe, "../modelo_accidentes.pkl")
    print("Modelo guardado en ../modelo_accidentes.pkl")

if __name__ == "__main__":
    main()