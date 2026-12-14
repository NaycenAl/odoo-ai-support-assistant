# odoo-ai-support-assistant

Module Odoo qui aide les agents de support client : il classe les tickets, les résume et propose une réponse grâce à l'IA. L'agent humain valide toujours avant l'envoi.

> Projet personnel en cours de développement.

## Objectif

Faire gagner du temps à une équipe de support en automatisant les tâches répétitives :

- classer un ticket (catégorie, priorité)
- en produire un résumé
- proposer une réponse en s'appuyant sur une base de connaissances, avec les sources citées

## Stack technique

- Odoo 17 (Python)
- FastAPI (service IA)
- PostgreSQL
- Docker et Docker Compose
- API LLM (Claude ou Mistral)

## Lancer le projet

Prérequis : Docker et Docker Compose.

```bash
git clone https://github.com/TON_COMPTE/odoo-ai-support-assistant.git
cd odoo-ai-support-assistant
docker compose up --build
```

Odoo est ensuite disponible sur http://localhost:8069.

## Feuille de route

- [ ] Environnement Docker (Odoo + PostgreSQL)
- [ ] Module Odoo : modèle Ticket, vues, menu
- [ ] Service IA FastAPI : classification et résumé
- [ ] Réponse proposée avec base de connaissances (RAG)
- [ ] Évaluation sur un jeu de tickets de test
- [ ] Tests et CI (GitHub Actions)
- [ ] Supervision (Grafana)
- [ ] Déploiement en ligne et démo

## Auteure

Naycen Aloulou, développeuse Python.