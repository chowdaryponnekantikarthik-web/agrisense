import os
import random
try:
    import numpy as np
    from PIL import Image
    import tensorflow as tf
    TF_AVAILABLE = True
except ImportError:
    TF_AVAILABLE = False
    print("WARNING: TensorFlow not imported. Using pure random fallback.")

MODEL_PATH = "crop_model.h5"

# Dummy mapping for realistic results
DISEASE_CLASSES = [
    {
        "status": "Healthy",
        "disease_name": "None",
        "treatment": "No treatment required. Maintain current watering and soil nourishment."
    },
    {
        "status": "Diseased",
        "disease_name": "Tomato Early Blight",
        "treatment": "Apply a fungicide containing chlorothalonil or copper. Avoid overhead watering to keep foliage dry."
    },
    {
        "status": "Diseased",
        "disease_name": "Potato Late Blight",
        "treatment": "Use protectant fungicides like mancozeb. Destroy infected plant debris immediately."
    },
    {
        "status": "Diseased",
        "disease_name": "Wheat Rust",
        "treatment": "Apply sulfur-containing fungicides early. Consider planting rust-resistant wheat varieties for the next season."
    }
]

def load_or_init_model():
    """
    Simulates loading a pre-trained Keras model.
    """
    if TF_AVAILABLE and os.path.exists(MODEL_PATH):
        try:
            return tf.keras.models.load_model(MODEL_PATH)
        except Exception as e:
            print(f"Failed to load model: {e}")
    return None

def predict_disease(image_path):
    """
    Analyzes an image to detect crop diseases.
    If a real model is provided, it can be executed here.
    Otherwise, we use a sophisticated simulated response for demonstration.
    """
    model = load_or_init_model()
    
    if model is not None and TF_AVAILABLE:
        try:
            # Code to preprocess and infer with the real model
            img = tf.keras.utils.load_img(image_path, target_size=(224, 224))
            img_array = tf.keras.utils.img_to_array(img)
            img_array = tf.expand_dims(img_array, 0) # Create a batch
            predictions = model.predict(img_array)
            class_idx = np.argmax(predictions[0])
            confidence = round(100 * np.max(predictions[0]), 2)
            
            result = DISEASE_CLASSES[class_idx % len(DISEASE_CLASSES)]
            result["confidence"] = confidence
            return result
        except Exception as e:
            print(f"Error during AI model inference: {e}")
            
    
    # --- FALLBACK SIMULATION ---
    # Randomly select a condition to show working functionality
    prediction = random.choice(DISEASE_CLASSES)
    # Generate a realistic-looking confidence score between 85% and 99%
    confidence = round(random.uniform(85.0, 99.8), 2)
    
    return {
        "status": prediction["status"],
        "disease_name": prediction["disease_name"],
        "treatment": prediction["treatment"],
        "confidence": confidence,
        "note": "Powered by AI Mock Model (Place your .h5 model in directory)"
    }
