#  Prediction Score Students 

In this repository applied EDA at the data, train a Machine Learning Model to predict the score a students with many features, later connect Mlflow with an API and deploy with Docker.

![Mlflow  ]()

## 🛠️ Tecnologías
* **Framework:** Docker y FastAPI.
* **Machine Learning:**  Mlflow, Scikit-Learn, Pandas, Numpy.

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


##  Prediction.

**Entrada (`Request Body`):**
```json
{
  "Hours_Studied": 0,
  "Previous_Scores": 0,
  "Sleep_Hours": 0,
  "Sample_Question_Papers_Practiced": 0
}
```
![Prediction Bodys](https://github.com/Imyairgonzalez/prediction_of_diabetes_with_docker-fast_api/blob/69edb4f35e516316f2ff285b07c0588c8537be66/result_predict.png)


**Salida (`Response`):**
```json
{
  "prediction": 78
}
```
