# Credit Card Fraud Detection UI

This project provides a simple web-based user interface for a credit card fraud detection model trained with Logistic Regression. The app allows a user to enter transaction feature values through a form and receive a prediction indicating whether the transaction is likely legitimate or fraudulent.

## Project Overview

The system uses a pre-trained machine learning model stored in the file `trained_model.sav`. The UI collects the required transaction features, sends them to the model, and returns:

- the predicted class
- the fraud probability percentage

The model is designed for the standard credit card fraud dataset feature format, which includes:

- `Time`
- `V1` to `V28`
- `Amount`

## Project Structure

```text
credit card fraud detection/
├── fraud_ui/
│   ├── app.py
│   ├── run.ps1
│   ├── requirements.txt
│   └── templates/
│       └── index.html
├── trained_model.sav
└── README.md
```

## Features

- Clean web form for entering transaction features
- Prediction using a saved Logistic Regression model
- Display of the predicted result and fraud probability
- Simple local deployment using Flask

## Requirements

Make sure you have Python installed on your machine.

The app depends on the following Python packages:

- Flask
- NumPy
- scikit-learn

You can install them using:

```powershell
pip install -r fraud_ui/requirements.txt
```

## Setup Instructions

### 1. Open the project folder

Navigate to the project root:

```powershell
cd "d:\credit card fraud detection"
```

### 2. Create and activate a virtual environment (recommended)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
cd .\fraud_ui
pip install -r requirements.txt
```

## Run the Application

### Option 1: Using the PowerShell runner

From the project folder:

```powershell
cd "d:\credit card fraud detection\fraud_ui"
.\run.ps1
```

### Option 2: Using Python directly

```powershell
cd "d:\credit card fraud detection\fraud_ui"
& "d:\credit card fraud detection\.venv\Scripts\python.exe" .\app.py
```

### Open the app in a browser

Once the server is running, open:

```text
http://127.0.0.1:5000/
```

## How the Model Works

The app loads the saved model file `trained_model.sav` when the server starts.

When a user submits the form:

1. The entered values are collected from the web form.
2. The values are converted into a NumPy array.
3. The array is passed to the trained Logistic Regression model.
4. The model predicts whether the transaction is:
   - `0` → legitimate transaction
   - `1` → fraudulent transaction
5. The app displays the prediction and probability score.

## Input Format

The form expects 30 numeric values in this order:

1. `Time`
2. `V1`
3. `V2`
4. `V3`
5. `V4`
6. `V5`
7. `V6`
8. `V7`
9. `V8`
10. `V9`
11. `V10`
12. `V11`
13. `V12`
14. `V13`
15. `V14`
16. `V15`
17. `V16`
18. `V17`
19. `V18`
20. `V19`
21. `V20`
22. `V21`
23. `V22`
24. `V23`
25. `V24`
26. `V25`
27. `V26`
28. `V27`
29. `V28`
30. `Amount`

## Example Inputs

You can test the app by entering sample numeric values. For example:

- `Time`: 1000
- `Amount`: 250
- `V1` to `V28`: numeric values matching the feature format used during training

## Notes

- This project is a local web app for demonstration and educational purposes.
- The model was trained using the credit card fraud detection dataset format.
- The prediction quality depends on the quality and compatibility of the saved model file.

## Troubleshooting

### App does not start

Check the following:

- Python is installed correctly
- The virtual environment is activated
- Packages are installed from `requirements.txt`
- You are running the command from the `fraud_ui` folder

### Model not loading

If the app shows an error related to the model file:

- confirm that `trained_model.sav` exists in the project root
- make sure the model file was not moved or renamed

## Future Improvements

Possible enhancements for this project include:

- improved UI design
- support for uploading CSV files
- better input validation
- adding charts and visual analytics
- deploying the app online with Flask or Streamlit

## License

This project is intended for educational and demonstration purposes.
