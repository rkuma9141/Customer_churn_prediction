from flask import Flask, request, render_template
import pickle
import numpy as np

# Load Trained Model
model_path = "chstomer churn (6).pkl"

with open(model_path, "rb") as file:
    model = pickle.load(file)

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    # Get input values
    features = [float(x) for x in request.form.values()]

    # Convert to NumPy Array
    final_features = np.array([features])

    # Prediction
    prediction = model.predict(final_features)

    if prediction[0] == 1:
        prediction_text = "🔴 Customer is likely to CHURN"
        prediction_color = "#ff4d4d"
    else:
        prediction_text = "🟢 Customer is NOT likely to CHURN"
        prediction_color = "#00ff7f"

    return render_template(
        "index.html",
        prediction_text=prediction_text,
        prediction_color=prediction_color
    )


if __name__ == "__main__":
    app.run(debug=True)