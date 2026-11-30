# Biblioteca

API REST para controle de empréstimos da biblioteca do campus, feita com Django, Django REST Framework, PostgreSQL e Docker.

Aluno: Matheus Rebelo Moreira de Oliveira

Matrícula: 202512181

GitHub: https://github.com/MatheusRbelo/Biblioteca

Docker Hub: https://hub.docker.com/r/matheusrbelo309/biblioteca-web

## Como rodar

Clonar o repositório:

    git clone https://github.com/MatheusRbelo/Biblioteca.git
    cd Biblioteca

Copiar o .env.example para .env e trocar a chave e a senha:

    cp .env.example .env

Subir com o Docker Compose:

    docker compose up --build

A API fica em http://localhost:8000/api/

## Rotas

- /api/livros/ e /api/livros/id/
- /api/leitores/ e /api/leitores/id/
- /api/emprestimos/ e /api/emprestimos/id/ (dá pra filtrar com ?status=EMPRESTADO ou ?status=DEVOLVIDO)
- /api/emprestimos/ativos/ (lista os empréstimos em aberto)

## Docker Hub

    docker pull matheusrbelo309/biblioteca-web:v1
