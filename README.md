# Heart Health Risk Estimator

A Streamlit demonstration app using a saved Logistic Regression classifier trained on the `HeartDisease` target in `heart.csv`.

> **Important:** This is an educational machine-learning project, not a medical device. It does not diagnose heart disease or predict stroke, and must not be used for medical decisions.

## Project files

- `app.py` — Streamlit user interface and prediction flow
- `Logistic_Regression_heart.pkl` — trained Logistic Regression model
- `scaler.pkl` — fitted StandardScaler used during training
- `columns.pkl` — expected one-hot encoded feature order
- `heart.csv` — source dataset
- `Heartdisease.ipynb` — exploration, preprocessing and model training notebook

## Run locally

Python 3.10+ is recommended. Use the same scikit-learn version used to create the pickle files (1.9.0) to avoid model compatibility issues.

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

If PowerShell blocks activation, run `python -m pip install -r requirements.txt` and `python -m streamlit run app.py` from a terminal where Python is available; activation is optional.

## Deploy on Streamlit Community Cloud

1. Push this project to a GitHub repository. Keep `app.py`, `requirements.txt`, and all three `.pkl` files in the repository root (or adjust the paths in `app.py`).
2. Open https://share.streamlit.io/ and sign in with GitHub.
3. Choose **Create app**, select the repository and branch, and set the main file path to `app.py`.
4. Deploy. Streamlit Cloud installs packages from `requirements.txt` and starts the app.
5. Open the app URL and test a few inputs. Check the deployment logs if a dependency or pickle-loading error occurs.

Do not commit credentials, private patient information, or other sensitive data. The current app does not need API keys or secrets.

## Important model-validation note

In the notebook, the test set is currently scaled using `scaler.fit_transform(X_test)`. That fits a second scaler on the test set and makes the reported evaluation inconsistent with the model's training transformation. Use `scaler.transform(X_test)` instead, and rerun the evaluation before reporting model performance. The saved scaler is fitted on the training data, which is the scaler the app uses.
