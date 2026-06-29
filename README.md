# Compteur d'exercices (pompes / squats)

Installation (Windows):

1. Créez un environnement virtuel (recommandé):

```
python -m venv .venv
.venv\Scripts\activate
```

2. Installez les dépendances:

```
pip install -r requirements.txt
```

3. Lancez l'application:

```
python fitness_counter.py --exercise both
```

Touches:
- Appuyez sur `q` pour quitter.

Notes:
- Le script utilise la caméra par défaut (index 0). Si vous avez plusieurs caméras, modifiez `cv2.VideoCapture(0)`.
- Le comptage est basé sur des angles de jointures (coude pour les pompes, genou pour les squats). Ajustez les seuils dans le code si nécessaire.

CI / Mobile build:

- Deux workflows GitHub Actions d'exemple ont été ajoutés dans `.github/workflows/` (`android-ci.yml`, `ios-ci.yml`). Ils sont des placeholders et doivent être configurés selon votre pipeline (signing, keystore, provisioning profiles).

Mobile build notes:

- Pour Android: utilisez `gradlew assembleRelease` dans le dossier `android/` d'un projet React Native. Configurez les secrets pour la signature.
- Pour iOS: build sur `macos-latest` et configurez les provisioning profiles et certificats.
