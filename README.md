# Model do Predykcji Cen Mieszkań

To repozytorium zawiera kod i dane potrzebne do predykcji cen mieszkań.

##  Zawartość repozytorium

- **Dane wejściowe**:
  - `mieszkanka-all.csv` — surowe dane
  - `mieszkanka-clean.csv` — dane po wstępnej obróbce
- **Modele**:
  - `model_xgboost.pkl` — wytrenowany model (XGBoost)
- **Notatniki Jupyter**:
  - `model.ipynb` — budowa modelu za pomocą AutoML
  - `model_xgboost.ipynb` — budowa modelu za pomocą XGBoost
  - `wykresy.ipynb` — wizualizacje wyników
- **Skrypty do aplikacji webowej**:
  - `webpage.py` — prosty interfejs web wykorzystujący model wytrenowany za pomocą AutoML
  - `webpage_xgboost.py` — webowy interfejs wykorzystujący model XGBoost

##  Jak używać

1. Sklonuj repozytorium:  
   ```bash
   git clone https://github.com/BartlomiejRyczek/model_do_predykcji_cen_mieszkan.git
   cd model_do_predykcji_cen_mieszkan

2. Zainstaluj zależności

3. Pobierz wytrenowane modele AutoML z Google Drive oraz stwórz lokalny katalog `best_model/` do którego skopiujesz pobrane modele:
   [Google Drive](https://drive.google.com/drive/folders/1Dh9O2z00v96R6W5Kxo4WWl_Fg_t9MjuD)

4. Uruchom skrypty do aplikacji webowej za pomocą komendy
   ```bash
   streamlit run webpage.py
   streamlit run webpage_xgboost.py

## UWAGA
- Folder best_model/ nie jest częścią repozytorium Git i nie powinien być dodawany do .gitignore.
- Zawiera duże pliki (modele) pobrane z Google Drive.
