#  Prediction Score Students 


In this repository applied EDA at the data, train a Machine Learning Model to predict the score a students with many features, later connect with Mlflow and API and deploy with Docker.

![Mlflow ](https://github.com/Imyairgonzalez/prediction_score_student_with_docker/blob/d2e6dafc7d8ed278ee906d666f47226463485d3d/mlflow_table.png)

## 🛠️ Tecnologías

**Framework:**
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/docker/docker-original.svg" height="40" alt="Docker" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/fastapi/fastapi-original.svg" height="40" alt="FastAPI" />

**Machine Learning:**
<img src="https://raw.githubusercontent.com/mlflow/mlflow/master/assets/icon.svg" height="40" alt="MLflow" />   
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/scikitlearn/scikitlearn-original.svg" height="40" alt="Scikit-Learn" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/pandas/pandas-original.svg" height="40" alt="Pandas" />
<img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/numpy/numpy-original.svg" height="40" alt="NumPy" />   
## 📁 Estructura


```text
.
├── Dockerfile
├── EDA.ipynb
├── README.md
├── __pycache__
│   └── main.cpython-314.pyc
├── app
│   └── prediction_studen_price.pkl
├── main.py
├── mlflow.db
├── mlruns
│   └── 0
│       ├── 1ec9d47badbb4ea2b85da77a0ec56a8c
│       │   └── artifacts
│       │       └── estimator.html
│       └── models
│           └── m-2eda430b3b7046f39b112225b098d672
│               └── artifacts
│                   ├── MLmodel
│                   ├── conda.yaml
│                   ├── model.pkl
│                   ├── python_env.yaml
│                   └── requirements.txt
├── requirements.txt
└── train_model.py
```

## ⚙️ Instalación y Uso

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/Imyairgonzalez/prediction_score_student_with_docker
   cd prediction_score_student_with_docker
   ```

2. **Levantar el Contenedor:**
   ```bash
   docker build -t prediction_score_student_with_docker . 
   docker run -d -p 8000:8000 prediction_score_student_with_docker
   ```

3. **Conexicon al servicio:**
   ```
   http://http://0.0.0.0:8000/docs
   ```


## 🔌 Individual Predict.

**Entrada (`Request Body`):**
```json
{
  "Hours_Studied": 10,
  "Previous_Scores": 80,
  "Sleep_Hours":9,
  "Sample_Question_Papers_Practiced": 5
}
```
![Prediction ](https://github.com/Imyairgonzalez/prediction_score_student_with_docker/blob/d2e6dafc7d8ed278ee906d666f47226463485d3d/api.png)

**Salida (`Response`):**
```json
{
  "prediction": 78
}
```
![Metricas de Desemepeño](https://github.com/Imyairgonzalez/prediction_score_student_with_docker/blob/d2e6dafc7d8ed278ee906d666f47226463485d3d/mlflow.png)


