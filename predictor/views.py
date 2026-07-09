import os
import cv2
import numpy as np
import tensorflow as tf
from django.conf import settings
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from tensorflow.keras.preprocessing import image
from .models import Product
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from .models import Product, PredictionHistory
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth import logout

def custom_logout(request):
    logout(request)
    return redirect('landing')
def custom_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # 🔥 Redirect based on role
            if user.is_staff:
                return redirect('dashboard')
            else:
                return redirect('home')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "predictor/login.html")

def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        user = User.objects.create_user(username=username, password=password)
        login(request, user)

        return redirect('home')

    return render(request, "predictor/register.html")

# ---------------------------
# Load AI Model Once
# ---------------------------
model_path = os.path.join(settings.BASE_DIR, "predictor", "model.h5")
model = tf.keras.models.load_model(model_path)

CLASS_NAMES = ['Alopecia', 'Dandruff', 'Healthy_face', 'Melasma', 'Rosacea', 'acne']
IMG_SIZE = 224

def detect_face(img_path):
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )

    img = cv2.imread(img_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
    )

    return len(faces) > 0
# ---------------------------
# Prediction Function
# ---------------------------
def predict_image(img_path):

    # 🔥 STEP 1: Face Detection
    face_present = detect_face(img_path)

    if not face_present:
        return "Invalid Image", 0

    # 🔥 STEP 2: Run AI Model
    img = image.load_img(img_path, target_size=(IMG_SIZE, IMG_SIZE))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)

    predictions = model.predict(img_array)

    confidence = float(np.max(predictions)) * 100
    predicted_class = CLASS_NAMES[np.argmax(predictions)]

    # Optional threshold safety
    if confidence < 65:
        return "Invalid Image", 0

    return predicted_class, confidence

# ---------------------------
# Home Page (User Side)
# ---------------------------
def home(request):
    result = None
    confidence = None
    products = None

    if request.method == "POST" and request.FILES.get("image"):
        img_file = request.FILES["image"]

        file_path = os.path.join(settings.MEDIA_ROOT, img_file.name)

        with open(file_path, 'wb+') as destination:
            for chunk in img_file.chunks():
                destination.write(chunk)

        # 🔥 First Predict
        result, confidence = predict_image(file_path)

        # 🔥 Then Fetch Products (case insensitive match)
        if result != "Invalid Image":
            products = Product.objects.filter(category__iexact=result)
        else:
            products = None

    return render(request, "predictor/home.html", {
        "result": result,
        "confidence": confidence,
        "products": products
    })


# ---------------------------
# Admin Dashboard
# ---------------------------
@login_required
def dashboard(request):
    if not request.user.is_staff:
        return redirect('/')

    total_users = User.objects.filter(is_staff=False).count()
    total_products = Product.objects.count()
    total_predictions = PredictionHistory.objects.count()

    products = Product.objects.all()
    history = PredictionHistory.objects.all().order_by('-created_at')

    context = {
        "total_users": total_users,
        "total_products": total_products,
        "total_predictions": total_predictions,
        "products": products,
        "history": history,
    }

    return render(request, "predictor/dashboard.html", context)

# ---------------------------
# Add Product (Custom Admin)
# ---------------------------
@login_required
def add_product(request):
    if not request.user.is_staff:
        return redirect('/')

    if request.method == "POST":
        name = request.POST.get("name")
        category = request.POST.get("category")
        image_file = request.FILES.get("image")
        amazon_link = request.POST.get("amazon_link")

        Product.objects.create(
            name=name,
            category=category,
            image=image_file,
            amazon_link=amazon_link
        )

        return redirect('dashboard')

    return render(request, "predictor/add_product.html")


# ---------------------------
# Delete Product
# ---------------------------
@login_required
def delete_product(request, product_id):
    if not request.user.is_staff:
        return redirect('/')

    product = Product.objects.get(id=product_id)
    product.delete()

    return redirect('dashboard')
def landing(request):
    return render(request, "predictor/landing.html")