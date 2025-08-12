import streamlit as st
import pandas as pd
import requests
import pickle

# ----------------------------
# Załaduj model z Pickle
@st.cache_resource
def load_model():
    with open("model_xgboost.pkl", "rb") as f:
        return pickle.load(f)

model = load_model()

st.title("📍 Predykcja ceny mieszkania (XGBoost)")

# ----------------------------
# Funkcja geokodująca adres
def get_coordinates(address):
    url = 'https://nominatim.openstreetmap.org/search'
    params = {'q': address, 'format': 'json', 'limit': 1}
    headers = {'User-Agent': 'mieszkanie-app/1.0'}
    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data:
            lat = float(data[0]['lat'])
            lng = float(data[0]['lon'])
            address_details = data[0].get('address', {})
            city = (
                address_details.get('city') or
                address_details.get('town') or
                address_details.get('village') or
                address_details.get('county') or
                "Nieznane"
            )
            return lat, lng, city
    except Exception as e:
        st.error(f"Błąd geokodowania: {e}")
    return None, None, None

# ----------------------------
# Formularz użytkownika
with st.form("prediction_form"):
    area = st.number_input("Metraż [m²]", value=50.0)
    rooms = st.number_input("Liczba pokoi", min_value=1, value=2)
    address = st.text_input("Adres mieszkania", "Warszawa, ul. Przykładowa 1")
    developer = st.text_input("Deweloper", "DOM Development")
    submitted = st.form_submit_button("Oblicz cenę")

# ----------------------------
# Predykcja po kliknięciu
if submitted:
    lat, lng, city = get_coordinates(address)
    if lat and lng:
        st.map(pd.DataFrame({'lat': [lat], 'lon': [lng]}))

        data_dict = {
            "developer": [developer],
            "investment": [city],
            "number": ["M.01"],  # możesz też dodać pole formularza, jeśli chcesz
            "area": [area],
            "rooms": [rooms],
            "lat": [lat],
            "lng": [lng]
        }

        input_df = pd.DataFrame(data_dict)

        try:
            prediction = model.predict(input_df)
            price = prediction[0]
            st.success(f"💰 Szacowana cena mieszkania: **{price:,.0f} zł**")
        except Exception as e:
            st.error(f"Błąd predykcji: {e}")
    else:
        st.error("❌ Nie udało się uzyskać współrzędnych dla podanego adresu.")
