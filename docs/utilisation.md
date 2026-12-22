# Régénérer le tableau de bord

Depuis la racine du dépôt, exécutez ces commandes avec Python 3.12.

```bash
python3.12 -m scripts.main --index-only
python3.12 -m unittest discover -s tests
```

La première commande régénère le README et les graphiques à partir des archives. La seconde lance les tests hors ligne. Codex assure séparément [la recherche sur le Web et la rédaction](daily.md). Aucune clé API n’est nécessaire.

## Publier une évolution

Dans chaque nouvelle copie, activer les contrôles avec `git config core.hooksPath .githooks`.
Depuis main synchronisée, lancer `python3.12 -m scripts.pr nom-court`. Créer les commits sur cette branche. Ajouter une ligne `Co-authored-by: Nom <adresse>` uniquement pour un coauteur réel avec son adresse GitHub confirmée. Décrire le rôle de Codex dans la PR.

Lancer ensuite `python3.12 -m scripts.pr` sans argument. Le script teste, pousse la branche, ouvre ou retrouve la PR et attend les tests GitHub avant fusion. En cas de blocage, consulter la PR et relancer depuis la même branche. Le compte personnel jsauron doit être connecté à gh. Les protections du serveur restent applicables.
