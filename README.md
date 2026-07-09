# SkinCare AI

SkinCare AI is a Django-based web application that uses a Machine Learning model to predict different skin diseases from uploaded images. Based on the prediction, the application provides information about the detected skin condition and helps users understand the possible disease.

---

## Features

- Upload skin images for prediction
- Machine Learning-powered skin disease classification
- User-friendly Django web interface
- Displays predicted skin disease
- Image upload support
- Admin panel for project management
- Easy to extend with additional disease classes

---

## Technologies Used

- Python 3.x
- Django
- TensorFlow / Keras
- OpenCV
- NumPy
- HTML
- CSS
- JavaScript

---

## Project Structure

```
skincare_ai/
│── config/
│── predictor/
│── training/
│── media/
│── manage.py
│── requirements.txt
│── README.md
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/deepakak8704-ux/skincare_ai.git
```

### 2. Go to the project directory

```bash
cd skincare_ai
```

### 3. Create a virtual environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000/
```

---

## How to Use

1. Open the application in your browser.
2. Upload a skin image.
3. Click the **Predict** button.
4. View the predicted skin disease and related information.

---

## Dataset

The model is trained on a skin disease image dataset containing multiple skin disease categories.

> **Note:** The trained model file (`model.h5`) is not included in this repository because GitHub limits files to 100 MB.

---

## Future Improvements

- Higher prediction accuracy
- More skin disease classes
- Treatment recommendations
- User authentication
- Prediction history
- Cloud deployment
- Mobile responsive UI

---

## Author

**Deepak**

GitHub: https://github.com/deepakak8704-ux