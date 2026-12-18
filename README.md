# Téléchargeur Vidéo / Reels

Front statique (GitHub Pages) + backend Flask/yt-dlp.

## Architecture
- `index.html` : interface, hébergée sur GitHub Pages.
- `server.py` : API (`/api/info`, `/api/download`), à héberger ailleurs (Render, Railway, Fly.io, VPS) via le `Dockerfile`.

GitHub Pages ne sait servir que des fichiers statiques : le backend doit tourner sur un autre service.

## Utilisation
1. Déployer le backend (Docker) et noter son URL.
2. Ouvrir la page GitHub Pages, ouvrir ⚙️ et saisir l'URL du backend.

## Local
```bash
pip install -r requirements.txt   # ffmpeg requis
python server.py
```

N'utilisez cet outil que pour du contenu dont vous avez les droits.
