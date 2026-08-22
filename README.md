For this one, I’d keep it **ML-focused** rather than trying to force it into your Java backend profile. Since you used **Python + CNN + Streamlit**, that is the strongest and most honest presentation.

# 🌱 Plant Disease Prediction

This project is an **image classification system built with Python and Convolutional Neural Networks (CNN)** to identify plant diseases from leaf images.

The application uses a trained CNN model to classify plant leaf images into different disease categories and provides an interactive interface using **Streamlit**.

## 🚀 Features

- 🌿 Plant leaf image classification
- 🧠 CNN-based image classification model
- 📷 Upload an image for prediction
- 🔍 Automatic disease classification
- 📊 Model prediction displayed through an interactive interface
- 🖥️ Streamlit-based web application
- 🐍 Built entirely with Python

## 🛠️ Tech Stack

### Machine Learning
- Python
- TensorFlow / Keras
- Convolutional Neural Networks (CNN)
- Image Processing

### Dataset
- PlantVillage Dataset

### Application
- Streamlit

### Tools
- Jupyter Notebook
- VS Code
- Git
- GitHub

## 🧠 How It Works

The application follows a simple image-classification pipeline:

```text
Plant Leaf Image
       ↓
Image Preprocessing
       ↓
Resize / Normalize Image
       ↓
CNN Model
       ↓
Feature Extraction
       ↓
Disease Classification
       ↓
Prediction
       ↓
Streamlit Interface
```

The CNN learns visual patterns from plant leaf images and uses those features to classify the uploaded image into the corresponding disease category.

## 📊 Dataset

The model was trained using the **PlantVillage Dataset**, a publicly available dataset containing images of healthy and diseased plant leaves.

**Kaggle Dataset:**

https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset

## 📂 Project Structure

```text
Plant-Disease-Prediction/
│
├── dataset/
├── model/
│   └── plant_disease_model.h5
│
├── app.py
├── train.py
├── requirements.txt
└── README.md
```

> The exact structure may vary depending on the current version of the repository.

## ▶️ Running Locally

### Prerequisites

- Python 3.x
- pip
- Git

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Plant-Disease-Prediction.git
cd Plant-Disease-Prediction
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔬 Model

The project uses a **Convolutional Neural Network (CNN)** for image classification.

The general workflow includes:

1. Loading the PlantVillage dataset
2. Preprocessing leaf images
3. Splitting the dataset into training and validation data
4. Training the CNN model
5. Evaluating the model
6. Saving the trained model
7. Loading the model in the Streamlit application
8. Predicting the disease from uploaded images

## 📚 Learning Outcomes

This project helped me gain practical experience with:

- Python for machine learning
- CNN architecture and image classification
- Image preprocessing
- Model training and evaluation
- TensorFlow / Keras
- Working with image datasets
- Model deployment through Streamlit
- Building an interactive ML application

## 🔮 Future Improvements

- [ ] Improve model accuracy
- [ ] Add data augmentation
- [ ] Improve prediction confidence
- [ ] Add more plant disease classes
- [ ] Deploy the Streamlit application
- [ ] Add treatment recommendations for detected diseases
- [ ] Experiment with transfer learning models

## 👨‍💻 Developer

**Pritam Dombare**

Computer Engineering Student  
Currently focused on **Java Backend Development, Spring Boot, REST APIs, and PostgreSQL**.

---

⭐ If you found this project useful, consider giving the repository a star!
