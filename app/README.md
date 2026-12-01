Pour démarrer l'application vulnérable

```bash
docker run --rm -p 5000:5000 -e DB_FILE=newsletter.db -e SECRET_KEY=testtest gaelroustan/newsletter:latest
```