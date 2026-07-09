import tensorflow as tf

# Load your saved model
model = tf.keras.models.load_model("predictor/model.h5")

# Print model structure
model.summary()