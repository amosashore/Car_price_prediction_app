import streamlit as st
import pandas as pd
import numpy as np
import pickle
from sklearn.preprocessing import LabelEncoder
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Amos Car Price Predictor",
    layout="wide"
)

# Custom CSS with car background images
st.markdown("""
    <style>
    /* Car background image with overlay */
    .stApp {
        background-image: 
            linear-gradient(rgba(0, 0, 0, 0.4), rgba(0, 0, 0, 0.4)),
            url('https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?q=80&w=1920');
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }
    
    /* Main content area with semi-transparent background */
    .main {
        padding: 2rem;
        background-color: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        margin: 20px;
        box-shadow: 0 10px 40px 0 rgba(0, 0, 0, 0.5);
        backdrop-filter: blur(10px);
    }
    
    /* Title styling */
    h1 {
        color: white !important;
        text-shadow: 2px 2px 6px rgba(0,0,0,0.8);
        font-weight: 700;
    }
    
    /* Subheader styling */
    h3 {
        color: white !important;
        text-shadow: 1px 1px 4px rgba(0,0,0,0.7);
    }
    
    /* Paragraph text styling */
    .main p {
        color: white;
        text-shadow: 1px 1px 3px rgba(0,0,0,0.6);
    }
    
    /* Button styling */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-size: 18px;
        padding: 12px;
        border-radius: 10px;
        border: none;
        font-weight: bold;
        box-shadow: 0 4px 15px 0 rgba(116, 79, 168, 0.75);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px 0 rgba(116, 79, 168, 0.9);
    }
    
    /* Prediction box styling */
    .prediction-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 30px;
        border-radius: 15px;
        text-align: center;
        margin-top: 20px;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        color: white;
    }
    
    .prediction-box h2 {
        color: white;
        margin-bottom: 10px;
    }
    
    .prediction-box h1 {
        color: #ffd700;
        text-shadow: 2px 2px 8px rgba(0,0,0,0.3);
        font-size: 3em;
    }
    
    /* Input widgets styling */
    .stSelectbox, .stSlider, .stNumberInput {
        background-color: rgba(255, 255, 255, 0.8);
        border-radius: 8px;
        padding: 5px;
    }
    
    /* Input labels styling - white color */
    label {
        color: white !important;
        font-weight: 600 !important;
        text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8);
    }
    
    /* Metric cards styling */
    [data-testid="stMetricValue"] {
        color: #1e3a8a;
        font-weight: bold;
    }
    
    /* Info box styling */
    .stAlert {
        background-color: rgba(255, 255, 255, 0.9);
        border-radius: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# Load the trained model
@st.cache_resource
def load_model():
    model_path = os.getenv('MODEL_PATH', 'best_random_forest_model.pkl')
    try:
        with open(model_path, 'rb') as file:
            model = pickle.load(file)
        return model
    except FileNotFoundError:
        st.error(f"Model file not found at {model_path}. Please ensure the model is saved.")
        return None

# Load data for encoding reference
@st.cache_data
def load_data():
    data_path = os.getenv('DATA_PATH', 'car_data_v2.csv')
    try:
        df = pd.read_csv(data_path)
        return df
    except FileNotFoundError:
        st.error(f"Data file not found at {data_path}.")
        return None

# Create label encoders
@st.cache_resource
def create_encoders(_df):
    encoders = {}
    # Brand encoder
    brand_encoder = LabelEncoder()
    brand_encoder.fit(_df['brand'].str.strip().str.title())
    encoders['brand'] = brand_encoder
    
    # Model encoder
    model_encoder = LabelEncoder()
    model_encoder.fit(_df['model'].str.strip().str.title())
    encoders['model'] = model_encoder
    
    return encoders

def main():
    # Header
    st.title("Amos Car Price Prediction App")
    st.markdown("### Predict used car prices using Machine Learning")
    st.markdown("---")
    
    # Load model and data
    model = load_model()
    df = load_data()
    
    if model is None or df is None:
        st.stop()
    
    encoders = create_encoders(df)
    
    # Create two columns for input
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📋 Car Details")
        
        # Brand selection
        brands = sorted(df['brand'].str.strip().str.title().unique())
        brand = st.selectbox("Select Brand", brands)
        
        # Model selection (filter by brand)
        models = sorted(df[df['brand'].str.strip().str.title() == brand]['model'].str.strip().str.title().unique())
        model_name = st.selectbox("Select Model", models)
        
        # Vehicle age
        vehicle_age = st.slider("Vehicle Age (years)", min_value=0, max_value=25, value=5)
        
        # Kilometers driven
        km_driven = st.number_input("Kilometers Driven", min_value=0, max_value=500000, value=50000, step=1000)
    
    with col2:
        st.subheader("⚙️ Specifications")
        
        # Mileage
        mileage = st.number_input("Mileage (km/l)", min_value=5.0, max_value=40.0, value=18.0, step=0.1)
        
        # Max power
        max_power = st.number_input("Max Power (bhp)", min_value=20.0, max_value=400.0, value=80.0, step=0.1)
        
        st.markdown("---")
        st.info("💡 All fields are required for accurate prediction")
    
    # Predict button
    st.markdown("---")
    if st.button("🔮 Predict Car Price"):
        try:
            # Calculate price_per_km
            if km_driven > 0:
                # Use a placeholder selling price for price_per_km calculation
                # We'll use the median selling price from the dataset
                median_price = df['selling_price'].median()
                price_per_km = median_price / km_driven
            else:
                price_per_km = 0
            
            # Encode categorical variables
            brand_encoded = encoders['brand'].transform([brand])[0]
            model_encoded = encoders['model'].transform([model_name])[0]
            
            # Create input DataFrame with correct feature order
            # Features: brand, model, vehicle_age, km_driven, mileage, max_power, price_per_km
            input_data = pd.DataFrame({
                'brand': [brand_encoded],
                'model': [model_encoded],
                'vehicle_age': [vehicle_age],
                'km_driven': [km_driven],
                'mileage': [mileage],
                'max_power': [max_power],
                'price_per_km': [price_per_km]
            })
            
            # Make prediction
            prediction = model.predict(input_data)[0]
            
            # Display prediction
            st.markdown("---")
            st.markdown(f"""
            <div class="prediction-box">
                <h2>🎉 Predicted Price 🎉</h2>
                <h1>₦ {prediction:,.2f}</h1>
                <p style="font-size: 16px; color: #f0f0f0;">
                    Based on the provided specifications
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            # Display input summary
            st.markdown("### 📊 Input Summary")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Brand & Model", f"{brand} {model_name}")
                st.metric("Vehicle Age", f"{vehicle_age} years")
            
            with col2:
                st.metric("Kilometers Driven", f"{km_driven:,} km")
                st.metric("Mileage", f"{mileage} km/l")
            
            with col3:
                st.metric("Max Power", f"{max_power} bhp")
                st.metric("Price/km", f"₦{price_per_km:.2f}")
            
        except Exception as e:
            st.error(f"Error making prediction: {str(e)}")
            st.error("Please ensure all inputs are valid.")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #1e3a8a; font-size: 14px; font-weight: 500;">
        <p>Built with Streamlit | Random Forest Model (R² Score: 0.96)</p>
        <p>© 2025 Car Price Prediction App by Amos Ashore</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
