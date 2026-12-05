# Étude CFD d'un profil NACA0015 – STAR-CCM+

![STAR-CCM+](https://img.shields.io/badge/STAR--CCM%2B-CFD-1f5fa8) ![Python](https://img.shields.io/badge/Python-post--traitement-3776AB?logo=python&logoColor=white) ![IPSA](https://img.shields.io/badge/IPSA-Projet%20acad%C3%A9mique-0b3d91)

Simulation numérique de l'écoulement autour d'une aile à profil **NACA0015** placée dans une soufflerie virtuelle. L'objectif est de calculer la portance et la traînée, puis de suivre l'évolution du coefficient de portance **CL** avec l'angle d'incidence jusqu'au décrochage.

> Projet académique réalisé à l'IPSA (avril 2025), par Khaled Rahmani.

## Sommaire
- [Démarche](#démarche)
- [Résultats](#résultats)
- [Analyse critique et limites](#analyse-critique-et-limites)
- [Contenu du dépôt](#contenu-du-dépôt)
- [Reproduire la figure](#reproduire-la-figure)

## Démarche

| Étape | Détail |
|---|---|
| Géométrie | Aile NACA0015 en 3D dans un domaine parallélépipédique (soufflerie virtuelle) |
| Maillage | Maillage volumique avec raffinement autour de l'aile |
| Physique | Écoulement stationnaire incompressible, modèle de turbulence **k-ε** |
| Conditions | Vitesse amont **10 m/s**, incidence de **0° à 50°** (12 calculs) |
| Convergence | Suivi des résidus (continuité, quantité de mouvement, k, ε) et des moniteurs de portance, traînée et CL |
| Post-traitement | Champs de vitesse et de pression, répartition de Cp le long de la corde, courbe CL(α) |

<p align="center">
  <img src="figures/domaine.png" width="45%" alt="Domaine de calcul">
  <img src="figures/maillage.png" width="45%" alt="Maillage">
</p>

## Résultats

### Convergence à 0° d'incidence
Les résidus de continuité et de quantité de mouvement descendent jusqu'à **10⁻⁵ – 10⁻⁶**. Le CL se stabilise à **−1,8·10⁻⁴**, ce qui revient à zéro : c'est le résultat attendu pour un profil symétrique à incidence nulle.

<p align="center">
  <img src="figures/residus.png" width="48%" alt="Résidus">
  <img src="figures/cl_iterations_0deg.png" width="48%" alt="CL en fonction des itérations">
</p>

### Champs de pression et de vitesse

<p align="center">
  <img src="figures/pression_surface_aile.png" width="32%" alt="Pression sur l'aile">
  <img src="figures/pression_plan_horizontal.png" width="32%" alt="Pression plan horizontal">
  <img src="figures/vecteurs_vitesse.png" width="32%" alt="Vecteurs vitesse">
</p>

On voit une dépression sur l'extrados, une surpression au bord d'attaque et des structures tourbillonnaires dans le sillage.

### Coefficient de portance en fonction de l'incidence

| α (°) | 0 | 4 | 7 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CL | ≈0 | 0,075 | 0,125 | 0,189 | 0,297 | 0,414 | 0,522 | 0,623 | 0,715 | **0,799** | 0,753 | 0,572 |

<p align="center"><img src="figures/cl_vs_incidence.png" width="70%" alt="CL en fonction de alpha"></p>

- La portance croît **linéairement** aux faibles incidences : dCL/dα ≈ 0,019 /°, soit 1,07 /rad.
- Le **CL maximal** est atteint vers **40°**. Au-delà, la portance chute nettement : c'est le **décrochage**.

## Analyse critique et limites

Les tendances sont physiquement correctes : la portance augmente linéairement puis s'effondre après un maximum. En revanche, les valeurs ne correspondent pas à celles d'un NACA0015 réel :

- **Angle de décrochage surestimé.** Expérimentalement, un NACA0015 décroche autour de **15–16°** aux nombres de Reynolds modérés. Le modèle **k-ε** standard prédit mal le décollement de la couche limite sous gradient de pression adverse.
- **Pente de portance faible.** On obtient 1,07 /rad, contre 2π ≈ 6,28 /rad pour la théorie des profils minces en 2D. Deux causes probables : les effets 3D d'une aile de faible allongement (tourbillons marginaux) et la surface de référence utilisée pour calculer le coefficient.

**Pistes d'amélioration :**
- utiliser le modèle **k-ω SST**, mieux adapté au décollement ;
- raffiner la couche limite (couches prismatiques, y⁺ ≈ 1) ;
- faire une étude 2D (allongement infini) pour comparer avec les données expérimentales ;
- vérifier la surface de référence des coefficients ;
- faire une étude d'indépendance au maillage.

## Contenu du dépôt

```
├── data/cl_vs_incidence.csv    # CL convergés pour les 12 incidences
├── figures/                    # Captures STAR-CCM+ et courbe CL(α)
├── rapport/                    # Rapport complet (PDF)
├── scripts/plot_polaire.py     # Tracé de CL(α) et calcul de la pente de portance
└── requirements.txt
```

## Reproduire la figure

```bash
pip install -r requirements.txt
python scripts/plot_polaire.py
```

**Outils :** Simcenter STAR-CCM+ · Python (NumPy, Matplotlib)
