import streamlit as st
import h2o
import pandas as pd
import requests

# Inicjalizacja H2O (tylko raz)
@st.cache_resource
def init_h2o_model():
    h2o.init()
    return h2o.load_model("best_model/StackedEnsemble_AllModels_3_AutoML_1_20250524_151430")

model = init_h2o_model()

st.title("📍 Predykcja ceny mieszkania (AutoML)")

# -------------------------
# Funkcja do pobierania współrzędnych
def get_coordinates(address):
    url = 'https://nominatim.openstreetmap.org/search'
    params = {
        'q': address,
        'format': 'json',
        'addressdetails': 1,
        'limit': 1
    }
    headers = {
        'User-Agent': 'mieszkanie-predictor/1.0 (twoj.email@example.com)'  # <- podaj dowolny e-mail
    }
    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        st.error(f"Błąd geokodowania: {e}")
        return None, None, None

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
    else:
        return None, None, None

# -------------------------
# Formularz użytkownika
with st.form("prediction_form"):
    area = st.number_input("Metraż [m²]", value=50.0)
    rooms = st.number_input("Liczba pokoi", min_value=1, value=2)
    address = st.text_input("Adres mieszkania", "Warszawa, ul. Przykładowa 1")
    developer = st.text_input("Deweloper", "DOM Development")
    submitted = st.form_submit_button("Oblicz cenę")

# -------------------------
# Predykcja po kliknięciu
if submitted:
    lat, lng, city = get_coordinates(address)
    if lat and lng:
        st.map(pd.DataFrame({'lat': [lat], 'lon': [lng]}))  # Mapa z lokalizacją

        data_dict = {
            "developer": [developer],
            "investment": [city],  # teraz bez filtrowania
            "area": [area],
            "rooms": [rooms],
            "lat": [lat],
            "lng": [lng]
        }

        input_df = pd.DataFrame(data_dict)
        input_h2o = h2o.H2OFrame(input_df)

        prediction = model.predict(input_h2o)
        price = prediction.as_data_frame().iloc[0, 0]

        st.success(f"💰 Szacowana cena mieszkania: **{price:,.0f} zł**")
    else:
        st.error("❌ Nie udało się uzyskać współrzędnych dla podanego adresu.")
