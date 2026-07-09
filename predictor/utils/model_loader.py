import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
import os

# Temporary dummy model loader (until we train real model)
MODEL_PATH = os.path.join("predictor", "models", "cnn_model.h5")

# If model does not exist yet, we create a dummy behavior
if os.path.exists(MODEL_PATH):
    model = tf.keras.models.load_model(MODEL_PATH)
else:
    model = None

CLASS_NAMES = [
    "Acne",
    "Rosacea",
    "Melasma",
    "Eczema",
    "Healthy_Face",
    "Dandruff",
    "Alopecia",
    "Scalp_Psoriasis"
]

def predict_image(img_path):
    # If model not trained yet
    if model is None:
        return "Healthy_Face", 85.0

    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0) / 255.0

    predictions = model.predict(img_array)
    confidence = float(np.max(predictions) * 100)
    predicted_class = CLASS_NAMES[np.argmax(predictions)]

    return predicted_class, confidence