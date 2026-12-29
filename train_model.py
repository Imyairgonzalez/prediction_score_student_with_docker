import pandas as pd
import joblib
import os
import mlflow
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.linear_model import LinearRegression
import numpy as np

# Carga de Datos

data = pd.read_csv("/Users/imyairgonzalez/github/repositorios/data_models/Student_Performance.csv")

# Creacion de variables dentro del Sistema

y = data["Performance Index"]
X = data[["Hours Studied",	"Previous Scores",	"Sleep Hours"	,"Sample Question Papers Practiced"]]

# Creacion de conjuntos de Validacion y Entrenamiento.

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


pipe = Pipeline([
    ("scaler", StandardScaler()),          
    ("regression", LinearRegression())       
])

# Definicion de Parametros dentro del Modelo y coeficientes buscados dentro del mismo
pipe.fit(X_train,y_train)
score_model= pipe.score(X_test,y_test)
print("Score de: ",score_model)

mlflow.sklearn.autolog()

with mlflow.start_run():
    model = LinearRegression()
    model.fit(X_train, y_train)



os.makedirs('app',exist_ok=True)
joblib.dump(pipe,'app/prediction_studen_price.pkl')
print("Modelo Entrenado y guardado.")


