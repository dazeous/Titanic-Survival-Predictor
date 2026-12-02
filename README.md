# Titanic Survival Predictor

A simple Titanic survival prediction app with a **FastAPI backend** and a **Streamlit frontend**. The model predicts survival based on gender, age, and passenger class.

## Project Structure

- `backend.py` - FastAPI app serving the prediction API
- `frontend.py` - Streamlit UI that calls the backend
- `titanic_pipeline.pkl` - trained scikit-learn pipeline
- `titanic_train.ipynb` - training notebook
- `Titanic-Dataset.csv` - dataset
- `requirements.txt` - Python dependencies

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Locally

1. Start the backend:

```bash
uvicorn backend:app --reload --host 127.0.0.1 --port 8000
```

2. Start the frontend in another terminal:

```bash
streamlit run frontend.py
```

The frontend reads `BACKEND_URL` and defaults to `http://127.0.0.1:8000`.

## API

### `GET /`
Health check.

### `POST /predict`
Request body:

```json
{
  "gender": "male",
  "age": 25,
  "pclass": 3
}
```

Response:

```json
{
  "prediction": 0,
  "probability": "12.34%"
}
```
