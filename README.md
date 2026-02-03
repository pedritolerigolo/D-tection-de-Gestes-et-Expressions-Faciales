# Détection de Gestes et Expressions Faciales

Application de vision par ordinateur utilisant MediaPipe pour détecter les gestes de la main et les expressions faciales en temps réel, et afficher différentes images en fonction des détections.

## Description

Ce projet capture le flux vidéo de votre webcam et :
- Détecte le nombre de doigts levés
- Détecte si la bouche est ouverte
- Affiche différentes images selon les gestes détectés

## Fonctionnalités

- **Détection de doigts** : Compte automatiquement le nombre de doigts levés (index, majeur, annulaire, auriculaire)
- **Détection d'expression faciale** : Détecte l'ouverture de la bouche
- **Affichage dynamique** : Change l'image affichée selon les gestes détectés

## Prérequis

- Python 3.7+
- Webcam fonctionnelle
- Les bibliothèques suivantes :
  - OpenCV (`cv2`)
  - MediaPipe (`mediapipe`)

## Installation

1. Clonez ou téléchargez ce projet

2. Créez un environnement virtuel sous python 3.11 (recommandé) :
```bash
python -m venv venv
```

3. Activez l'environnement virtuel :
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Installez les dépendances :
```bash
pip install opencv-python mediapipe
```

## Structure des fichiers

Le projet nécessite les fichiers d'images suivants dans le même répertoire que le script :

- `base.jpg` - Image affichée par défaut
- `4.jpg` - Image affichée quand 4 doigts ou plus sont levés
- `bouche.jpg` - Image affichée quand la bouche est ouverte

## Utilisation

1. Assurez-vous que les trois images requises sont présentes dans le répertoire

2. Lancez l'application :
```bash
python launch.py
```

3. Deux fenêtres s'ouvriront :
   - **Detection** : Affiche le flux vidéo en temps réel avec les points de détection
   - **Rendu** : Affiche l'image correspondant au geste détecté

4. Pour quitter l'application, appuyez sur la touche **Échap** (Escape)

## Comment utiliser les gestes

- **Par défaut** : L'image `base.jpg` est affichée
- **4 doigts levés ou plus** : L'image `4.jpg` s'affiche
- **Bouche ouverte** : L'image `bouche.jpg` s'affiche (prioritaire sur les autres gestes)

## Configuration

Vous pouvez ajuster les paramètres de détection dans le code :

```python
# Sensibilité de détection des mains
mains = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)

# Sensibilité de détection du visage
visage = mp_face_mesh.FaceMesh(min_detection_confidence=0.7)

# Seuil d'ouverture de la bouche
if abs(levre_inf - levre_sup) > 0.04:  # Ajustez cette valeur
```

## Dépannage

**Erreur : "Impossible de charger l'une des images"**
- Vérifiez que les fichiers `base.jpg`, `4.jpg` et `bouche.jpg` sont présents dans le même dossier que le script

**La webcam ne s'ouvre pas**
- Vérifiez que votre webcam est connectée et fonctionnelle
- Essayez de changer l'index de la caméra : `cv2.VideoCapture(1)` au lieu de `cv2.VideoCapture(0)`

**Détection imprécise**
- Assurez-vous d'avoir un bon éclairage
- Ajustez les valeurs de `min_detection_confidence` et `min_tracking_confidence`

## Notes techniques

- La détection des doigts se fait en comparant la position verticale des bouts des doigts avec leurs articulations
- La détection de la bouche ouverte mesure la distance verticale entre la lèvre supérieure et inférieure
- L'image de la webcam est inversée horizontalement pour un effet miroir plus naturel

## Licence

Ce projet est fourni à des fins éducatives et de démonstration.

## Contributions

Les améliorations et suggestions sont les bienvenues !