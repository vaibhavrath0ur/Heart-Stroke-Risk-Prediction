# 🫀 Heart Disease Prediction Using Machine Learning

A Machine Learning-based web application that predicts the possibility of heart disease based on different health-related parameters. The application uses a trained Logistic Regression model and provides an interactive interface developed using Streamlit.

## 🚀 Live Application

**Try the deployed application here:**

🔗 [Heart Disease Prediction – Live Demo](https://heart-stroke-risk-prediction-kgpznfxpwxrj5ywdigdr75.streamlit.app/)

The application is deployed using **Streamlit Community Cloud** and can be accessed directly through a web browser.

---

## 📌 Project Overview

Heart disease is one of the major health concerns worldwide. Early identification of potential risk factors can help people understand the importance of monitoring their heart health.

This project demonstrates how Machine Learning can be used to classify the possibility of heart disease based on patient health information.

The application collects different health parameters from users, preprocesses the input data, and passes it to a trained Logistic Regression model to generate a prediction.

The application also displays the model's estimated probability for the positive class and allows users to view the processed input values.

**Note:** This project focuses on heart disease classification, not stroke prediction.

---

## 🎯 Project Objectives

- Develop a Machine Learning model for heart disease classification.
- Understand and preprocess healthcare-related data.
- Apply Logistic Regression for binary classification.
- Perform feature encoding and standardization.
- Build an interactive frontend using Streamlit.
- Integrate the trained Machine Learning model with the web application.
- Deploy the application using Streamlit Community Cloud.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning and preprocessing |
| Logistic Regression | Classification algorithm |
| StandardScaler | Feature scaling |
| Joblib | Saving and loading trained model files |
| Streamlit | Interactive web application |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Jupyter Notebook | Model development and experimentation |
| Git & GitHub | Version control and project hosting |

---

## 📊 Dataset Information

The project uses a Heart Disease dataset containing **918 records and 12 columns**, including the target variable.

The dataset contains patient information and different medical measurements used to train the classification model.

### Input Features

The model uses the following parameters:

| Feature | Description |
|---|---|
| Age | Age of the patient |
| Sex | Gender of the patient |
| ChestPainType | Type of chest pain |
| RestingBP | Resting blood pressure |
| Cholesterol | Serum cholesterol level |
| FastingBS | Whether fasting blood sugar is above 120 mg/dL |
| RestingECG | Resting electrocardiogram results |
| MaxHR | Maximum heart rate achieved |
| ExerciseAngina | Exercise-induced angina |
| Oldpeak | ST depression induced by exercise |
| ST_Slope | Slope of the peak exercise ST segment |

### Target Variable

The target column is `HeartDisease`.

- **0:** No heart disease
- **1:** Heart disease

The dataset contains 508 positive-class records and 410 negative-class records.

---

## 🤖 Machine Learning Model

The project uses **Logistic Regression**, a supervised Machine Learning algorithm used for binary classification.

### Model Development Process

1. Import the dataset using Pandas.
2. Perform initial data exploration and analysis.
3. Check the dataset for missing values and duplicate records.
4. Separate independent variables and the target variable.
5. Convert categorical features into numerical representations using One-Hot Encoding.
6. Split the dataset into training and testing sets.
7. Apply StandardScaler for feature scaling.
8. Train the Logistic Regression model.
9. Evaluate the model using the testing dataset.
10. Save the trained model and preprocessing components using Joblib.

### Preprocessing Techniques

**1. One-Hot Encoding**

Categorical variables such as Sex, ChestPainType, RestingECG, ExerciseAngina and ST_Slope are converted into numerical columns.

**2. Feature Scaling**

StandardScaler is used to standardize numerical features before passing them to the Logistic Regression model.

**3. Model Prediction**

The trained model predicts one of two classes:

- Class 0 – No heart disease
- Class 1 – Heart disease

The application also displays the model's estimated probability for class 1.

---

## ✨ Application Features

- Interactive and user-friendly Streamlit interface.
- Modern medical-themed frontend design.
- Organized patient information input sections.
- Input fields for different health-related parameters.
- Integration with a trained Logistic Regression model.
- Automatic input preprocessing and feature scaling.
- Heart disease classification results.
- Model-estimated probability display.
- Option to view the encoded values passed to the model.
- Online deployment using Streamlit Community Cloud.

---

## 📂 Project Structure

```text
Heart-Stroke-Risk-Prediction/
│
├── app.py
│
├── Heartdisease.ipynb
│
├── heart.csv
│
├── Logistic_Regression_heart.pkl
├── scaler.pkl
├── columns.pkl
│
├── requirements.txt
├── README.md
└── .gitignore
```

### Important Files

- `app.py` – Main Streamlit application containing the frontend and prediction functionality.
- `Heartdisease.ipynb` – Jupyter Notebook containing data exploration, preprocessing, model training and evaluation.
- `heart.csv` – Dataset used for Machine Learning.
- `Logistic_Regression_heart.pkl` – Saved trained Logistic Regression model.
- `scaler.pkl` – Saved StandardScaler used during model training.
- `columns.pkl` – Saved feature-column order required for prediction.
- `requirements.txt` – Contains the Python libraries required to run the application.
- `.gitignore` – Specifies files and folders that should not be tracked by Git.

---

## ⚙️ Installation and Setup

Follow these steps to run the project on your local computer.

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd Heart-Stroke-Risk-Prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Required Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the Streamlit Application

```bash
streamlit run app.py
```

### 7. Open the Application

After running the command, open the following URL in your browser:

```text
http://localhost:8501
```

The application will now be available locally.

---

## 🌐 Deployment

The project is deployed using **Streamlit Community Cloud**.

### Deployment Steps

1. Upload the complete project to a GitHub repository.
2. Visit [Streamlit Community Cloud](https://share.streamlit.io/).
3. Sign in using your GitHub account.
4. Click on Create App.
5. Select the GitHub repository and branch.
6. Set `app.py` as the main application file.
7. Click Deploy.
8. After successful deployment, Streamlit provides a public application URL.

### Live Project

🔗 https://heart-stroke-risk-prediction-kgpznfxpwxrj5ywdigdr75.streamlit.app/

---

## 📦 Requirements

The project uses the following Python dependencies:

```text
streamlit>=1.40,<2
pandas>=2.2,<3
joblib>=1.4,<2
scikit-learn==1.9.0
```

The scikit-learn version is pinned to match the version used to create the saved model and scaler files.

---

## 🔮 Future Improvements

Some improvements that can be considered in future versions include:

- Comparing multiple classification algorithms such as Random Forest, SVM and KNN.
- Improving model performance through hyperparameter tuning.
- Adding a confusion matrix and classification report.
- Implementing ROC-AUC evaluation and visualization.
- Adding feature importance and model interpretability.
- Improving input validation and user experience.
- Evaluating the model using additional and more diverse datasets.
- Integrating clinically validated prediction methods if the project is developed further for healthcare applications.

---

## ⚠️ Disclaimer

This application is developed for educational and Machine Learning demonstration purposes only.

It is not a clinically validated medical device and does not provide a medical diagnosis or clinically validated personal risk assessment. The model's output should not be used to make healthcare decisions or replace professional medical advice.

---

## 👨‍💻 Author

Developed as a Machine Learning project to explore the application of Logistic Regression in healthcare-related classification problems.

**Technologies:** Python | Machine Learning | Logistic Regression | Scikit-learn | Streamlit


