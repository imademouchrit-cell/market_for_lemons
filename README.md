# Simulation du marché des voitures d'occasion

Projet académique inspiré du modèle d'Akerlof (1970) sur l'asymétrie d'information.
L'idée est de simuler comment un marché peut s'effondrer quand les acheteurs ne connaissent pas la vraie qualité des voitures.

# Ce que fait le projet

On part de 50 voitures avec des qualités aléatoires. À chaque tour, les acheteurs proposent un prix basé sur la qualité moyenne estimée. Les vendeurs dont la voiture vaut bien plus que le prix proposé quittent le marché. Les voitures restantes se dévaluent légèrement. Le marché finit par s'effondrer quand plus personne n'accepte de vendre.

# Visualisations

- Evolution du prix proposé par les acheteurs au fil des itérations
- Evolution du nombre de voitures restantes sur le marché
- Nombre de ventes par itération

# Paramètres

- `nbr_voitures` — nombre de voitures au départ
- `prix_min` / `prix_max` — fourchette de qualité des voitures
- `facteur_acheteur` — disposition à payer des acheteurs (1.1 = 10% au dessus de la moyenne)

# Librairies

```
matplotlib
random
```

# Lancer le projet

```bash
python market_for_lemons.py
```

# Contexte économique

Ce modèle illustre la sélection adverse : les bons vendeurs quittent progressivement le marché car le prix proposé ne reflète pas la vraie valeur de leur voiture. Il ne reste que les mauvaises voitures, ce qui fait baisser encore le prix, jusqu'à l'effondrement total du marché.
