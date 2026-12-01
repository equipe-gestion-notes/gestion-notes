# Guide de contribution

## Identité Git
Chaque membre commite avec son propre compte GitHub et l'e-mail associé :
git config user.name "Votre Nom"
git config user.email "email-de-votre-compte-github"

## Hooks partagés
Les hooks du dossier `.githooks/` sont versionnés. Chaque membre les active une fois, après le clone :

    git config core.hooksPath .githooks

- `commit-msg` refuse un message qui ne suit pas Conventional Commits.
- `pre-commit` refuse un fichier `.env`, une clé privée et tout fichier de plus de 5 Mo.

Sous Windows, le fichier `.gitattributes` force les fins de ligne Unix (LF) sur les hooks : sans lui, ils ne s'exécutent pas.
Un hook peut être contourné avec `--no-verify` : c'est interdit dans l'équipe, et la CI revérifie les messages de commit.

Pour vérifier que les hooks sont actifs : `git commit --allow-empty -m "test"` doit être refusé.

## Branches (GitFlow)
- main : versions publiées, protégée
- develop : intégration, protégée
- feature/<numéro>-<sujet> ou fix/<numéro>-<sujet> : créées depuis develop
- release/<version> : préparation d'une version, créée depuis develop
- hotfix/<version> : correctif en production, créé depuis main

Personne ne pousse directement sur main ou develop. Pas de git push --force sur une branche partagée.

## Messages de commit
Format Conventional Commits : type(portée): description
Types : feat, fix, docs, style, refactor, test, chore, ci.
Exemple : feat(notes): moyenne pondérée
Un commit = une modification logique.

## Pull requests
1. Créer la branche depuis develop.
2. Nettoyer l'historique avant la revue : git rebase -i develop
3. Ouvrir la PR vers develop avec "Closes #<numéro>" dans la description.
4. Signaler dans la PR tout code écrit avec une IA.
5. La PR est relue et approuvée par un autre membre avant fusion.

## Secrets
Aucun secret dans le dépôt (clé, mot de passe, fichier .env).