# 🌱 Crop Recommendation System using Machine Learning

## 📌 Project Overview

This project is a Machine Learning-based Crop Recommendation System that predicts the most suitable crop based on soil nutrient levels and climatic conditions. The system helps in making data-driven agricultural decisions to improve crop productivity and sustainability.

## 🎯 Problem Statement

Farmers often face difficulty in selecting the appropriate crop due to varying soil nutrients and environmental conditions. This project aims to recommend the optimal crop using machine learning techniques.

## 📊 Dataset Information

The dataset includes:

- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- pH value
- Rainfall

Total Records: 2200+  
Total Crop Categories: 22

## Target :

- Crop Label (eg: Rice, Maize,Cotton, etc)

## 🧠 Machine Learning Workflow

### 1️⃣ Data Exploration

- Checked dataset structure
- Verified missing values
- Analyzed crop distribution
- Performed statistical summary

### 2️⃣ Data Preprocessing

- Separated input features (X) and target variable (y)
- Performed train-test split (80:20 ratio)

### 3️⃣ Model Training

The following models were implemented:

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

- Random Forest achieved the highest accuracy and was selected as the final model.

### 4️⃣ Model Evaluation

- Accuracy Score
- Classification Report
- Confusion Matrix
- Feature Importance Analysis

## 📈 Results

- Final Model: Random Forest Classifier
- Accuracy Achieved: 97% – 99%
- High prediction reliability across all 22 crop categories
  Feature importance analysis indicated that soil nutrients and rainfall significantly influence crop selection.

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Streamlit (for deployment )

## 🚀 How to Run the Project

1. Clone the repository
2. Install dependencies:
   pip install -r requirements.txt
3. Run the model:
   python model.py
4. If using Streamlit:
   streamlit run app.py

## 🌍 Real-World Impact

This project contributes to Precision Agriculture by:

- Supporting data-driven crop selection
- Reducing risk in farming decisions
- Improving crop yield
- Promoting sustainable agricultural practices
  practices

## 🔮Future Improvements

- Hyperparameter tuning using GridSearchCV
- Cross-validation for better model reliability
- Deployment on cloud platform
- Integration with real-time weather APIs
- Mobile-friendly UI enhancement

## 👩‍💻 Author

Tejasri Kancharla
