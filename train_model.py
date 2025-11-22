"""
Script to train and save the Random Forest model for car price prediction
Run this script to generate the best_random_forest_model.pkl file
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_squared_error, r2_score
import pickle
import warnings
warnings.filterwarnings('ignore')

print("Loading dataset...")
df = pd.read_csv(r"C:\Users\Amos\OneDrive\Desktop\car_price_ prediction_app\car_data_v2.csv")

print(f"Initial shape: {df.shape}")

# Data cleaning
print("\nCleaning data...")
df_cleaned = df.copy()

# Remove duplicates
print(f"Before removing duplicates: {df_cleaned.shape}")
df_cleaned.drop_duplicates(inplace=True)
print(f"After removing duplicates: {df_cleaned.shape}")

# Clean categorical columns
cols_to_clean = ['car_name', 'brand', 'model']
for col in cols_to_clean:
    df_cleaned[col] = df_cleaned[col].str.strip().str.title()

# Outlier treatment using IQR capping
def cap_outliers_iqr(df_cleaned, column):
    q1 = df_cleaned[column].quantile(0.25)
    q3 = df_cleaned[column].quantile(0.75)
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    capped_series = df_cleaned[column].clip(lower=lower_bound, upper=upper_bound)
    df_cleaned[column] = capped_series
    return df_cleaned

print("\nCapping outliers...")
for col in ['km_driven', 'max_power', 'selling_price', 'mileage']:
    df_cleaned = cap_outliers_iqr(df_cleaned, col)

# Feature engineering
print("\nCreating new features...")
df_cleaned['price_per_km'] = df_cleaned['selling_price'] / df_cleaned['km_driven']

# Feature selection - drop unnecessary columns
df_cleaned = df_cleaned.drop(['seats', 'car_name'], axis=1)

# Label encoding
print("\nEncoding categorical variables...")
le = LabelEncoder()
for col in ['brand', 'model']:
    df_cleaned[col] = le.fit_transform(df_cleaned[col])

# Prepare features and target
X = df_cleaned.drop(['selling_price'], axis=1)
y = df_cleaned['selling_price']

print(f"\nFeatures: {list(X.columns)}")

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"Training set size: {X_train.shape}")
print(f"Test set size: {X_test.shape}")

# Train Random Forest with hyperparameter tuning
print("\nTraining Random Forest model with hyperparameter tuning...")
print("This may take a few minutes...")

rf = RandomForestRegressor(random_state=42)

param_grid = {
    'n_estimators': [50, 100],
    'max_depth': [None, 10, 20],
    'max_features': ['sqrt', 'log2'],
    'min_samples_split': [2, 5],
    'min_samples_leaf': [1, 2],
}

grid_search = GridSearchCV(
    estimator=rf,
    param_grid=param_grid,
    cv=5,
    scoring='neg_mean_squared_error',
    verbose=2,
    n_jobs=-1,
    error_score='raise'
)

grid_search.fit(X_train, y_train)

print(f"\nBest parameters: {grid_search.best_params_}")

# Get best model
best_rf_model = grid_search.best_estimator_

# Retrain on full training data
best_rf_model.fit(X_train, y_train)

# Evaluate
y_pred = best_rf_model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
rmse = np.sqrt(mse)

print(f"\n{'='*50}")
print("Model Performance:")
print(f"{'='*50}")
print(f"MSE: {mse:,.2f}")
print(f"RMSE: {rmse:,.2f}")
print(f"R² Score: {r2:.4f}")
print(f"{'='*50}")

# Feature importance
print("\nFeature Importances:")
importances = best_rf_model.feature_importances_
feature_names = X_train.columns
for name, importance in sorted(zip(feature_names, importances), 
                               key=lambda x: x[1], reverse=True):
    print(f"{name}: {importance:.4f}")

# Save the model
model_path = 'best_random_forest_model.pkl'
with open(model_path, 'wb') as file:
    pickle.dump(best_rf_model, file)

print(f"\n✓ Model saved successfully as '{model_path}'")
print(f"✓ Model is ready to use in the Streamlit app!")
