# Pyxel Push (Sokoban)

## Description du projet
Une adaptation du jeu de puzzle Sokoban, Pyxel Push, a été créée en Python à l’aide de la bibliothèque graphique Pyxel. Vous incarnez un personnage (@) qui doit déplacer des caisses ($) sur des cases cibles (.) à travers plusieurs niveaux (level1. txt, level2. txt, level3. txt) où vous devez vous frayer un chemin depuis le bloc vert (𝙩𝙭𝙩) sans vous faire coincer par les murs (#).

## Installation et lancement

### Prérequis
- Python 3 installé
- Bibliothèque `pyxel`

### Installation et exécution (Linux / WSL 2)
```bash
cd /mnt/c/Users/mathy/Desktop/LPTF/Projets/B1/Jeu_video/pyxel-push
python3 -m venv .venv
source .venv/bin/activate
pip install pyxel
python main.py
