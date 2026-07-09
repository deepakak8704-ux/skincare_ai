import cv2
import mediapipe as mp

def validate_face(image_path):
    mp_face = mp.solutions.face_detection
    detector = mp_face.FaceDetection()

    img = cv2.imread(image_path)
    if img is None:
        return False

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = detector.process(rgb)

    if results.detections:
        return True
    return False