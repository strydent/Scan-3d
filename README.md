# Fusion de scans 3D

Outil Python qui assemble plusieurs scans 3D d'un grand objet, comme une statue, en un seul modèle 3D.

## Comment ça marche
1. Charge tous les scans (.ply ou .pcd) d'un dossier.
2. Aligne chaque scan sur l'ensemble déjà assemblé.
3. Fusionne les nuages de points.
4. Crée un maillage 3D et l'exporte en .ply et .stl.

## Installation
```
pip install -r requirements.txt
```

## Utilisation
```
python fusion_scans.py mon_dossier
```
Les fichiers statue.ply et statue.stl sont créés dans le dossier courant.

## Conseils
- Les scans doivent se chevaucher d'environ 30 %.
- Garde un éclairage constant pendant les prises.
- Si l'alignement échoue, ajuste la valeur VOXEL dans le code.
- Les scans doivent avoir la même échelle.
