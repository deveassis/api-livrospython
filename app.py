# 1. Objetivo - Criar uma API para CRUD de uma livraria.
# 2. URL BASE - localhost
# 3. Endpoints:
    #/livros (GET)
    #/livros/id (GET)
    #/livro/id (PUT)
    #/livro/id (DELETE)
    #/livro (POST)


from flask import Flask, jsonify, request

app = Flask(__name__)

## API - CRUD de uma livraria

# Aqui seria uma simulacao de POST JSON para armazenamento de livros
livros = [
    {
        'id' : 1,
        'titulo' : 'Armas da programação',
        'autor': 'Juliano Ramos'
    },

     {
        'id' : 2,
        'titulo' : 'Arquitetura de software',
        'autor': 'Juliano Ramos'
    },

     {
        'id' : 2,
        'titulo' : 'Python para desenvolvedores',
        'autor': 'Juliano Ramos'
    }
]


#Consultar todos os livros
@app.route('/livros', methods=['GET'])
def obter_livros():
    return jsonify(livros)


#Consultar livro por id
@app.route('/livros/<int:id>', methods=['GET'])
def obter_livro_id(id):
    for livro in livros:
        if livro.get('id') == id:
            return jsonify(livro), 200
        else:
            return jsonify({'message': 'Livro nao encontrado'}), 404



#Atualizar livro por id
@app.route('/livros/<int:id>', methods=['PUT'])
def editar_livro_por_id(id):
    livro_alterado = request.get_json()
    for indice,livro in enumerate(livros):
        if livro.get('id') == id:
            livros[indice].update(livro_alterado)
            return jsonify(livro_alterado), 200
        else:
            return jsonify({'message': 'Livro nao encontrado'}), 404
        


#Criar livro
@app.route('/livros', methods=['POST'])
def criar_livro():
    novo_livro = request.get_json()
    livros.append(novo_livro)
    return jsonify(novo_livro), 201
    



#Deletar livro por id
@app.route('/livros/<int:id>', methods=['DELETE'])
def deletar_livro_porid(id):
    for i, livro in enumerate(livros):
        if livro.get('id') == id:
            #livros.pop(i) ou
            livros.remove(i)
            return jsonify({'message': 'Livro deletado com sucesso'}, livros), 200
        else:
            return jsonify({'message': 'Livro nao encontrado'}), 404
## Instanciando o servidor local
app.run(port=5000,host='localhost',debug=True)