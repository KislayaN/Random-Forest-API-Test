# Random Forest API Test

This project demonstrates how to train a Random Forest machine learning model and expose predictions through a Flask API.

## Project Structure

```text
rf-api-test/
│
├── app.py                 # Flask API
├── model-rf-training.py   # Model training script
├── covid-toy.csv          # Dataset
├── rfc-model.pkl          # Trained model
├── rf-requirements.txt    # Dependencies
├── README.md
```

## Prerequisites

- Python 3.10+
- Git
- Postman (optional)

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd rf-api-test
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r rf-requirements.txt
```

## Train the Model

Run:

```bash
python model-rf-training.py
```

This generates:

```text
rfc-model.pkl
```

which is used by the API for predictions.

## Run the API

Start the Flask application:

```bash
python app.py
```

The server will start at:

```text
http://127.0.0.1:5000
```

## Test the API

### Endpoint

```http
POST /predict
```

### Full URL

```text
http://127.0.0.1:5000/predict
```

### Request Body

Select:

```text
Body → Raw → JSON
```

Send:

```json
{
    "age": 23,
    "gender": 1,
    "fever": 101.0,
    "cough": 1,
    "city": "Kolkata"
}
```

### Example Response

```json
{
    "prediction": 1
}
```

## Testing with Postman

1. Open Postman.
2. Select POST method.
3. Enter:

```text
http://127.0.0.1:5000/predict
```

4. Go to Body → Raw → JSON.
5. Paste:

```json
{
    "age": 23,
    "gender": 1,
    "fever": 101.0,
    "cough": 1,
    "city": "Kolkata"
}
```

6. Click Send.
7. View the prediction returned by the model.

## Technologies Used

- Python
- Flask
- Scikit-Learn
- Pandas
- NumPy
- Joblib

## Author

Kislaya N