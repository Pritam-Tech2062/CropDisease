import os
import json
from PIL import Image
import numpy as np
import tensorflow as tf
import streamlit as st
import requests
import datetime


# Get working directory
working_dir = os.path.dirname(os.path.abspath(__file__))

# Load trained model
model_path = os.path.join(working_dir, 'trained_model', 'plant_disease_prediction_model.h5')
model = tf.keras.models.load_model(model_path)

# Load class indices
class_indices = json.load(open(os.path.join(working_dir, 'class_indices.json')))


# Function to load and preprocess image
def load_and_preprocess_image(image, target_size=(224, 224)):

    img = Image.open(image)

    img = img.resize(target_size)

    img_array = np.array(img)

    img_array = np.expand_dims(img_array, axis=0)

    img_array = img_array.astype('float32') / 255.

    return img_array


# Function to predict image class
def predict_image_class(model, image, class_indices):

    preprocessed_img = load_and_preprocess_image(image)

    predictions = model.predict(preprocessed_img)

    predicted_class_index = np.argmax(predictions, axis=1)[0]

    predicted_class_name = class_indices[str(predicted_class_index)]

    confidence = float(np.max(predictions))

    return predicted_class_name, confidence


# Streamlit UI
st.title("🌿 Plant Disease Classifier")

uploaded_image = st.file_uploader(
    "Upload a plant leaf image",
    type=["jpg", "jpeg", "png"]
)


if uploaded_image is not None:

    image = Image.open(uploaded_image)

    col1, col2 = st.columns(2)

    with col1:
        resized_img = image.resize((200, 200))
        st.image(resized_img, caption="Uploaded Image")

    with col2:

        if st.button("Classify"):

            prediction, confidence = predict_image_class(model, uploaded_image, class_indices)

            st.success(f"Prediction: {prediction}")

            st.write(f"Confidence: {confidence:.2f}")

            # Relay Webhook URL
            webhook = "https://hook.relay.app/api/v1/playbook/cmmkxi1xa07c20qlzftt24j56/trigger/3NsQruRZUV1q3ejRE6-YUQ"

            # Data to send
            data = {
                "disease": prediction,
                "confidence": confidence,
                "image": uploaded_image.name,
                "time": str(datetime.datetime.now())
            }

            try:
                requests.post(webhook, json=data)
                st.success("Result saved to Google Sheets via Relay")
            except:
                st.warning("Could not send data to Relay")
