# 🚀 Quick Start Guide - Car Price Prediction App

## Step 1: Open Terminal in Project Folder
```powershell
cd "c:\Users\Amos\OneDrive\Desktop\car_price_ prediction_app"
```

## Step 2: Activate Virtual Environment (if created)
```powershell
.\.venv\Scripts\Activate.ps1
```

## Step 3: Install Dependencies (if not already installed)
```powershell
pip install -r requirements.txt
```

## Step 4: Run the Application
```powershell
streamlit run app.py
```

## Step 5: Use the App
1. The app will open in your browser at `http://localhost:8501`
2. Select car brand and model
3. Enter vehicle specifications
4. Click "Predict Car Price" to get the estimate

## 🎯 What You Can Do
- Predict prices for used cars
- Compare different brands and models
- See how age and mileage affect pricing
- Get instant predictions with 93% accuracy

## 📁 Project Files
- `app.py` - Main Streamlit application
- `best_random_forest_model.pkl` - Trained ML model (✓ Generated)
- `.env` - Environment variables configuration
- `requirements.txt` - Python dependencies
- `train_model.py` - Script to retrain the model
- `README.md` - Full documentation

## 🔄 To Retrain the Model
If you want to retrain the model with new data:
```powershell
& ".\.venv\Scripts\python.exe" train_model.py
```

## 🛑 To Stop the App
Press `Ctrl + C` in the terminal where Streamlit is running.

---
**Ready to use! 🎉**
