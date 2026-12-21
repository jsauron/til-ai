# Régénérer le tableau de bord

Depuis la racine du dépôt, exécutez ces commandes avec Python 3.12.

```bash
python3.12 -m scripts.main --index-only
python3.12 -m unittest discover -s tests
```

La première commande régénère le README et les graphiques à partir des archives. La seconde lance les tests hors ligne. Codex assure séparément [la recherche sur le Web et la rédaction](daily.md). Aucune clé API n’est nécessaire.
