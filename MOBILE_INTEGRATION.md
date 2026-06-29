# Intégration mobile (exemple React Native)

Le backend Flask expose une route `POST /analyze` qui accepte un champ `image` (multipart/form-data). L'application mobile doit capturer une image de la caméra (JPEG/PNG) et l'envoyer au backend pour analyse.

Exemple (React Native using `fetch`):

```js
const form = new FormData();
form.append('image', { uri: photoUri, name: 'pic.jpg', type: 'image/jpeg' });

const res = await fetch('http://<IP_DEV>:5000/analyze', {
  method: 'POST',
  body: form,
  headers: { 'Content-Type': 'multipart/form-data' },
});
const json = await res.json();
// json contient les angles et points de repère
```

Notes:
- Remplacez `<IP_DEV>` par l'adresse IP locale de la machine qui exécute le backend.
- L'application mobile peut envoyer des images régulières (ex: 1 par seconde) et maintenir l'état de `RepCounter` côté mobile ou côté serveur.
- Pour une latence plus faible, utilisez une solution native (ML Kit / TensorFlow Lite / MediaPipe sur mobile).
