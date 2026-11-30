# Biblioteca - API REST

API REST para controle de empréstimos da biblioteca do campus (Django + Django REST Framework + PostgreSQL + Docker).

- **Aluno:** Matheus Rebelo Moreira de Oliveira
- **Matrícula:** 202512181
- **GitHub:** https://github.com/MatheusRbelo/biblioteca
- **Docker Hub:** https://hub.docker.com/r/SEU_USUARIO/biblioteca-web

## Como rodar

1. Clonar o repositório:
   ```
   git clone https://github.com/MatheusRbelo/biblioteca.git
   cd biblioteca
   ```
2. Criar o `.env` a partir do exemplo (e trocar a chave e a senha):
   ```
   cp .env.example .env
   ```
   No PowerShell: `Copy-Item .env.example .env`
3. Subir com o Docker Compose:
   ```
   docker compose up --build
   ```
4. A API fica em: http://localhost:8000/api/

## Rotas

| Rota | Métodos |
|---|---|
| `/api/livros/` | GET, POST |
| `/api/livros/<id>/` | GET, PUT, PATCH, DELETE |
| `/api/leitores/` | GET, POST |
| `/api/leitores/<id>/` | GET, PUT, PATCH, DELETE |
| `/api/emprestimos/` | GET, POST (filtro: `?status=EMPRESTADO` ou `?status=DEVOLVIDO`) |
| `/api/emprestimos/<id>/` | GET, PUT, PATCH, DELETE |
| `/api/emprestimos/ativos/` | GET |

## Imagem no Docker Hub

```
docker pull SEU_USUARIO/biblioteca-web:v1
```
