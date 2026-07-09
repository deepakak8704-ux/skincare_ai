import tensorflow as tf

train_ds = tf.keras.utils.image_dataset_from_directory(
    "training/dataset",
    image_size=(224,224),
    batch_size=32
)

print("Class names:", train_ds.class_names)