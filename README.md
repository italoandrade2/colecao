# Minha Coleção — Séries

Projeto avaliativo M2 pt1 · ADS · Desenvolvimento Web Fullstack
Django (backend) + React com Vite (frontend).

## Integrantes

- Italo Andrade Costa - RGM: 11261103546
- Heitor Scatena Chaves - RGM: 11261102621
- Henry Nunes Schoeffer - RGM: 1126111454
- Marcos Vinícius dos Santos Pereira - RGM: 11261103161

## Variante

Séries — app `series`, model `Serie` com os campos `titulo`, `plataforma`, `ano` e `avaliacao`.

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/api/series/` | Lista todas as séries |
| POST | `/api/series/` | Cadastra uma série (201 com o `id`; 400 com `{"erro": "..."}` se inválida) |
| GET | `/api/series/resumo/` | `total`, `media_avaliacao` e `melhor` |

Validação: `avaliacao` de 0 a 10 e `ano` de 1900 a 2026.
CORS liberado apenas para `http://localhost:5173`.

## Como rodar o backend

```bash
pip install django 
pip install django-cors-headers
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

O backend sobe em http://127.0.0.1:8000/ (admin em `/admin/`).

Para rodar os testes: `python manage.py test`

## Como rodar o frontend

```bash
cd frontend
npm install
npm run dev
```

O frontend sobe em http://localhost:5173/.
