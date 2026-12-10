# Pyxel Push (Sokoban)

## Description du projet
**Pyxel Push** est une adaptation du jeu de réflexion **Sokoban** développée en Python avec la bibliothèque graphique **Pyxel**[cite: 1]. Le joueur contrôle un personnage (`@`) qui doit pousser des caisses (`$`) sur des cases cibles (`.`) à travers plusieurs niveaux (`niveau1.txt`, `niveau2.txt`, `niveau3.txt`) sans rester bloqué contre les murs (`#`)[cite: 1, 2, 3].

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
