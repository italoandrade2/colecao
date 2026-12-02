# Minha Coleção — Séries

Projeto avaliativo M2 pt1 e pt2 · ADS · Desenvolvimento Web Fullstack
Django (backend) + React com Vite (frontend) + MySQL (banco de dados relacional).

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

## Pré-requisitos

Antes de iniciar, instale os seguintes programas:
- Python
- Node.js
- MySQL Comunnity Server
- MySQL Workbench
- Git

## Como rodar o banco de dados

Execute os comandos SQL:
```bash
CREATE DATABASE colecao
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

CREATE USER 'seu_usuario'@'localhost'
IDENTIFIED BY 'sua_senha';

GRANT ALL PRIVILEGES ON colecao.*
TO 'seu_usuario'@'localhost';

FLUSH PRIVILEGES;
```

Substitua seu_usuario e sua_senha pelas credenciais escolhidas individualmente.

## Como rodar o backend

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Renomeie o arquivo .env.example para .env e preencha com suas credenciais. Use o usuário e senha criados no banco de dados.

```bash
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

Para exibir os registros no MySQL, execute o comando:

```bash
SELECT * FROM series_serie;
```