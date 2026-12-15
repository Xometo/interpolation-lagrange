# Interpolation de Lagrange en Python et en C

Calcul du polynôme d'interpolation de Lagrange à partir de 11 mesures expérimentales (distance parcourue en fonction du temps), puis évaluation de la courbe interpolée tous les 0,02 s entre 0 et 1,40 s.

Le même algorithme est implémenté deux fois :

- **`lagrange.py`** : calcul et tracé des points mesurés et de la courbe interpolée avec Matplotlib
- **`lagrange.c`** : calcul en C et écriture des résultats dans deux fichiers CSV (`temps_interpol.csv` et `distance_interpol.csv`)

Le dossier `docs/` contient l'algorithme rédigé et les captures d'exécution des deux programmes.

Projet de cours, UTT, printemps 2025.

## Exécution

```bash
# Python
pip install matplotlib
python lagrange.py

# C
gcc lagrange.c -o lagrange
./lagrange
```
