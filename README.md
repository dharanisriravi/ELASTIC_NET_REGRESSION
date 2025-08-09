# Stress Level Estimator

## Overview
The Stress Level Estimator is a machine learning-based web application that predicts an individual's stress level based on various input factors such as sleep duration, work hours, physical activity, and more.  
The project uses the **Elastic Net Regression** model to balance between L1 (Lasso) and L2 (Ridge) regularization, ensuring both accuracy and generalization.

The user interface is designed to be calm, beautiful, and friendly for stressed users, making the experience relaxing and easy to use.

---

## Features
- Predict stress levels in real-time based on lifestyle and work-related inputs.
- Uses **Elastic Net Regression** for accurate and balanced predictions.
- Calming and visually appealing UI for stressed individuals.
- Simple, intuitive, and responsive design.
- Backend built with Flask for fast and lightweight performance.

---

## Tech Stack

### Machine Learning
- Python
- Elastic Net Regression (`scikit-learn`)

### Backend
- Flask

### Frontend
- HTML5
- CSS3 (Soothing UI design)
- Jinja2 Templates

---

## Project Structure

 ![structure](image.png)

 ## Installation and Setup

### 1. Clone the Repository

  git clone https://github.com/your-username/stress-level-estimator.git
  cd stress-level-estimator
### 2. Create and Activate Virtual Environment

  python -m venv venv
  # Activate on Windows
venv\Scripts\activate
  # Activate on Mac/Linux
  source venv/bin/activate

### 3. Install Dependencies

   pip install -r requirements.txt
### 4. Train the Model (Optional)

   python train_model.py
### 5. Run the Application

   python app.py

## Usage
  Open the application in your browser at http://127.0.0.1:5000/.

  Enter your details such as sleep hours, work hours, and physical activity.

  Click Predict Stress Level.

  View your predicted stress level in a calm, friendly interface.

 ## Example Inputs


  ![input](image-1.png)
  
## Output Example

   ![output](image-2.png)


## Requirements

  Python 3.8+

  Flask

  scikit-learn

  pandas

  numpy

### AUTHOR
  R.DHARANI SRI