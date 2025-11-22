# 🚗 Car Price Prediction Application

A machine learning web application for predicting used car prices built with Streamlit and Random Forest algorithm.

## 📊 Project Overview

This application uses a trained Random Forest Regressor model to predict used car prices based on various features such as brand, model, vehicle age, kilometers driven, mileage, and maximum power. The model achieves an impressive **R² Score of 0.96**, explaining 96% of the variance in car prices.

## 🎯 Features

- **Interactive Web Interface**: User-friendly Streamlit interface
- **Real-time Predictions**: Instant price predictions based on car specifications
- **High Accuracy**: Random Forest model with 96% R² score
- **Comprehensive Input Options**: Select from multiple brands and models
- **Visual Feedback**: Clean and professional UI with prediction results
- **Environment Configuration**: Secure configuration using environment variables

## 🛠️ Technologies Used

- **Python 3.x**
- **Streamlit**: Web application framework
- **Scikit-learn**: Machine learning library
- **Pandas**: Data manipulation
- **NumPy**: Numerical computing
- **Python-dotenv**: Environment variable management

## 📁 Project Structure

```
car_price_prediction_app/
│
├── app.py                              # Main Streamlit application
├── best_random_forest_model.pkl        # Trained ML model
├── car_data_v2.csv                     # Dataset for reference
├── requirements.txt                    # Python dependencies
├── .env                                # Environment variables
├── README.md                           # Project documentation
└── Amos_Ashore - ML_Capstone_project.ipynb  # Model training notebook
```

## 🚀 Installation & Setup

### 1. Clone or Navigate to Project Directory

```powershell
cd "c:\Users\Amos\OneDrive\Desktop\car_price_ prediction_app"
```

### 2. Create Virtual Environment (Recommended)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4. Ensure Model File Exists

Make sure `best_random_forest_model.pkl` is present in the project directory. If not, run the Jupyter notebook to train and save the model.

### 5. Configure Environment Variables

The `.env` file contains:
- `MODEL_PATH`: Path to the trained model file
- `DATA_PATH`: Path to the dataset file

You can modify these paths if needed.

## 🎮 Running the Application

### Start the Streamlit App

```powershell
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

## 📝 How to Use

1. **Select Brand**: Choose the car brand from the dropdown
2. **Select Model**: Choose the specific model (filtered by brand)
3. **Enter Vehicle Age**: Use the slider to set the car's age in years
4. **Enter Kilometers Driven**: Input the total kilometers the car has been driven
5. **Enter Mileage**: Specify the fuel efficiency (km/l)
6. **Enter Max Power**: Input the engine's maximum power (bhp)
7. **Click "Predict Car Price"**: Get the predicted price instantly

## 🔍 Model Performance

The Random Forest model was trained with the following results:

- **Mean Squared Error (MSE)**: 547,298,617
- **R² Score**: 0.96 (96% accuracy)
- **Root Mean Squared Error (RMSE)**: ₹36,136

### Feature Importance

1. **price_per_km**: ~30% (Most important)
2. **vehicle_age**: ~27%
3. **max_power**: ~19%
4. **km_driven**: ~15%
5. **mileage**: ~5%
6. **brand**: ~2%
7. **model**: ~2%

## 🔐 Environment Variables

The application uses the following environment variables (stored in `.env`):

```env
MODEL_PATH=best_random_forest_model.pkl
DATA_PATH=car_data_v2.csv
APP_TITLE=Car Price Predictor
APP_VERSION=1.0.0
```

## 📊 Model Training

The model was trained using:
- **Dataset**: 2,119 used car records (after cleaning)
- **Algorithm**: Random Forest Regressor
- **Hyperparameter Tuning**: GridSearchCV with 5-fold cross-validation
- **Best Parameters**:
  - n_estimators: 100
  - max_depth: 20
  - max_features: 'sqrt'
  - min_samples_split: 2
  - min_samples_leaf: 1

## 🐛 Troubleshooting

### Model File Not Found
If you see "Model file not found", ensure:
1. The `best_random_forest_model.pkl` file exists in the project directory
2. Run the last cell of the Jupyter notebook to save the model
3. Check the `MODEL_PATH` in `.env` file

### Data File Not Found
Ensure `car_data_v2.csv` is in the project directory and the path in `.env` is correct.

### Module Not Found Errors
Install all dependencies:
```powershell
pip install -r requirements.txt
```

## 👨‍💻 Author

**Amos Ashore**
- ML Capstone Project
- Advanced Data Science Module

## 📄 License

This project is created for educational purposes as part of a Machine Learning Capstone Project.

## 🙏 Acknowledgments

- Dataset source: Used car data
- Framework: Streamlit
- ML Library: Scikit-learn

---

**Built with ❤️ using Python and Machine Learning**
