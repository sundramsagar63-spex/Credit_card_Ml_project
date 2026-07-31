from flask import Flask, render_template, request
import pickle
import numpy as np
import os

app = Flask(__name__)

MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'trained_model.sav')

try:
    with open(MODEL_PATH, 'rb') as f:
        model = pickle.load(f)
except Exception as exc:
    model = None
    MODEL_ERROR = str(exc)
else:
    MODEL_ERROR = None

FEATURE_NAMES = [
    'Time', 'V1', 'V2', 'V3', 'V4', 'V5', 'V6', 'V7', 'V8', 'V9', 'V10',
    'V11', 'V12', 'V13', 'V14', 'V15', 'V16', 'V17', 'V18', 'V19', 'V20',
    'V21', 'V22', 'V23', 'V24', 'V25', 'V26', 'V27', 'V28', 'Amount'
]

@app.route('/')
def index():
    return render_template('index.html', model_error=MODEL_ERROR)

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return render_template('index.html', model_error=MODEL_ERROR, error='The model could not be loaded.')

    try:
        values = []
        for feature in FEATURE_NAMES:
            raw_value = request.form.get(feature, '').strip()
            if raw_value == '':
                return render_template('index.html', error='Please fill in all fields.', model_error=MODEL_ERROR)
            values.append(float(raw_value))

        input_data = np.array([values], dtype=float)
        prediction = int(model.predict(input_data)[0])
        probability = float(model.predict_proba(input_data)[0][1])

        if prediction == 1:
            result = 'Fraudulent Transaction'
            color = 'danger'
        else:
            result = 'Legitimate Transaction'
            color = 'success'

        return render_template(
            'index.html',
            result=result,
            probability=probability * 100,
            color=color,
            values=request.form,
            model_error=MODEL_ERROR
        )
    except Exception as exc:
        return render_template('index.html', error=f'Prediction failed: {exc}', model_error=MODEL_ERROR)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
