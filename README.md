# WBJEE Counselling Rank Predictor 2025

[![Python](https://img.shields.io/badge/python-3.12-blue?logo=python)](https://www.python.org/)
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://wbjee-orcr.streamlit.app)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Predict WBJEE B.Tech closing ranks based on historical counselling data. This project includes **data exploration, model training, and a Streamlit app** for interactive predictions and visualization.

---

## 📂 Repository Structure

| File                         | Description                                                                     |
| ---------------------------- | ------------------------------------------------------------------------------- |
| `eda.ipynb`                  | Exploratory Data Analysis on WBJEE counselling data                             |
| `model.ipynb`                | Model training and evaluation (Ridge, Lasso, Random Forest, XGBoost, CatBoost)  |
| `wbjee_cr_model.pkl`         | Trained CatBoost model for predicting closing ranks                             |
| `wbjee_counselling_data.csv` | Merged and transformed WBJEE counselling data (2021–2024)                       |
| `app.py`                     | Streamlit web app for interactive predictions and historical rank visualization |
| `requirements.txt`           | Python dependencies                                                             |

---

## 🛠 Features

- Predict **closing rank** for a given combination of:
  - Institute
  - Program
  - Stream
  - Quota
  - Category
  - Round
- Uses **historical mean opening rank** for prediction
- Supports **“All” selections** for aggregation
- Interactive **historical trend chart** showing opening and closing ranks over years
- Fully reactive: updates predictions automatically on input change

---

## 🚀 Installation

1. Clone the repository:

```bash
git clone https://github.com/lakhindarpal/wbjee-orcr.git
cd wbjee-orcr
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
# Linux/Mac
source .venv/bin/activate
# Windows
.venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 💻 Running the App

```bash
streamlit run app.py
```

- Open the link in your browser
- Select institute, program, stream, quota, category, and round
- View predicted closing rank and historical trend chart

---

## 📊 Model Details

- Models trained and compared:

  - Ridge Regression
  - Lasso Regression
  - Random Forest
  - XGBoost
  - CatBoost (**final selected model**)

- Evaluation metrics: R², MAE, RMSE
- Final model saved as `wbjee_cr_model.pkl`

---

## ⚠️ Notes

- Predictions are based on historical counselling data (2021–2024)
- If no historical data exists for a combination, the app will show a warning instead of predicting
- Dataset has been cleaned, merged, and transformed for consistent modelling

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
