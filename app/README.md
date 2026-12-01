# Application vulnérable Newsletter

## Introduction

Pour démarrer l'application vulnérable

```bash
docker run --rm -p 5000:5000 -e DB_FILE=newsletter.db -e SECRET_KEY=testtest gaelroustan/newsletter:latest
```

Accéder ensuite à l'application à travers votre navigateur en utilisant l'adresse http://localhost:5000.

## Mission 1

A partir de la route `/subscribe`, il faut récupérer la date de première inscription.

## Mission 2

A partir de la route `/subscribe`, récupérer tous les inscrits.

## Mission 3

A partir de la route `/subscribe`, récupérer toutes les tables utilisées par cette application.
