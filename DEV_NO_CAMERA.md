# Développement sans caméra

Si votre poste de développement n'a pas de caméra (ou si vous développez une app mobile séparée), voici plusieurs méthodes pour tester la détection/compteur sans accès direct à une webcam:

1) Utiliser le backend Flask et envoyer des images statiques
- Lancez le backend:

```
python backend/server.py
```

- Utilisez le script `backend/test_send.py` pour envoyer une image d'essai:

```
python backend/test_send.py sample_images/test1.jpg
```

Le serveur renverra les angles et points clés (pose) détectés.

2) Émulateur Android / iOS
- Sur un émulateur Android standard use `10.0.2.2` pour atteindre le backend local.
- Pour l'émulateur iOS utilisez `localhost` (sur macOS) ou l'adresse IP de la machine.

3) Envoyer des frames d'une vidéo enregistrée
- Vous pouvez extraire des images d'une vidéo (ffmpeg ou OpenCV) et les poster au backend en boucle pour simuler un flux.

4) Utiliser ngrok pour rendre le backend accessible au mobile physique
- Installez et lancez ngrok vers le port 5000:

```
ngrok http 5000
```

- Remplacez l'URL dans l'app mobile par celle fournie par ngrok.

5) Tests automatiques simples
- Le script `backend/test_send.py` est un utilitaire léger pour automatiser l'envoi d'images et inspecter les résultats.

Conseils:
- Capturez plusieurs images avec différentes positions pour calibrer les seuils (`down_thr`, `up_thr`) dans `fitness_counter.py` et `backend/server.py`.
- Pour de meilleures performances en production mobile, envisagez MediaPipe sur l'appareil (Android/iOS) plutôt que d'envoyer toutes les images au backend.
