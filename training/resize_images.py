import os
from PIL import Image

DATASET_PATH = "dataset"
SIZE = (224, 224)

total_resized = 0
total_deleted = 0

for folder in os.listdir(DATASET_PATH):
    folder_path = os.path.join(DATASET_PATH, folder)

    if os.path.isdir(folder_path):
        print(f"\nProcessing folder: {folder}")

        for filename in os.listdir(folder_path):
            file_path = os.path.join(folder_path, filename)

            # Only process image files
            if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
                try:
                    img = Image.open(file_path).convert("RGB")
                    img = img.resize(SIZE)
                    img.save(file_path)
                    total_resized += 1
                except Exception as e:
                    print(f"Deleting corrupted image: {file_path}")
                    os.remove(file_path)
                    total_deleted += 1

print("\n==============================")
print(f"Total images resized: {total_resized}")
print(f"Corrupted images deleted: {total_deleted}")
print("All images processed successfully.")