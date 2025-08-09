from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load model and scaler
with open("model/stress_model.pkl", "rb") as f:
    model, scaler = pickle.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        age = float(request.form['age'])
        sleep = float(request.form['sleep_hours'])
        work = float(request.form['work_hours'])
        activity = float(request.form['physical_activity'])
        mood = float(request.form['mood_level'])

        features = np.array([[age, sleep, work, activity, mood]])
        features_scaled = scaler.transform(features)
        prediction = model.predict(features_scaled)[0]

        prediction = round(prediction, 2)

        if prediction < 40:
            message = "You seem quite relaxed. Keep it up!"
            mood_color = "#A7F3D0"  # pastel green
        elif prediction < 70:
            message = "Moderate stress detected. Consider short breaks."
            mood_color = "#FDE68A"  # pastel yellow
        else:
            message = "High stress level! Take a deep breath and relax."
            mood_color = "#FCA5A5"  # pastel red

        return render_template('result.html', prediction=prediction, message=message, mood_color=mood_color)
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True)
