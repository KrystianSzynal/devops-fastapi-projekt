# DevOps FastAPI Projekt

Proste REST API w Pythonie (FastAPI) z testami jednostkowymi, pipeline'em CI/CD w GitHub Actions oraz wdrożeniem na Azure App Service.

## Endpointy
- `GET /` – status aplikacji, środowisko oraz stan konfiguracji sekretu
- `GET /products` – przykładowa lista produktów
- `GET /docs` – dokumentacja Swagger UI

## Uruchomienie lokalne
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ruff check .
pytest -v
uvicorn main:app --reload
```
