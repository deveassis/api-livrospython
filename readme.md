# API CRUD de Livraria - Flask

## 1. Objetivo
Criar uma API simples em Python utilizando Flask para gerenciar um CRUD (Create, Read, Update, Delete) de livros de uma livraria.

---

## 2. URL Base
http://localhost:5000

yaml
Copiar
Editar

---

## 3. Endpoints

| Método | Endpoint         | Descrição                          |
|--------|----------------|------------------------------------|
| GET    | `/livros`       | Retorna todos os livros cadastrados |
| GET    | `/livros/<id>`  | Retorna um livro pelo seu ID       |
| POST   | `/livros`       | Adiciona um novo livro             |
| PUT    | `/livros/<id>`  | Atualiza um livro existente pelo ID |
| DELETE | `/livros/<id>`  | Remove um livro pelo ID            |

---

## 4. Estrutura de Dados

Exemplo de um livro armazenado:

```json
{
    "id": 1,
    "titulo": "Armas da programação",
    "autor": "Juliano Ramos"
}

O armazenamento dos livros é feito em memória, usando uma lista de dicionários para simulação.

## 5. Como Executar
Certifique-se de ter Python e Flask instalados.

Salve o arquivo com a API (app.py, por exemplo).

Execute o comando:
bash
Copiar
Editar
python app.py
Acesse os endpoints via Postman, Insomnia ou navegador
Para testar os endpoints POST, PUT e DELETE, utilize ferramentas como Postman, Insomnia, ou qualquer cliente HTTP que suporte requisições com JSON.
