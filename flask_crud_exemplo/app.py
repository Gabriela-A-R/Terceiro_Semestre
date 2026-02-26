#coisas basicas: 
from flask import Flask, jsonify

app = Flask(__name__) #cria uma insatancia da classe flask

#Rotas: 
@app.route('/aluno', methods=['GET'])
def aluno():
    campoA = {'id': '001','nome': 'ana','idade': '22','materia': 'portugues','observacoes': 'nenhuma'}
    return jsonify(campoA) #para aparecer no http

@app.route('/turma', methods=['GET'])
def turma():
    campoT = {'id': '001', 'descricao': 'nenhuma', 'professor_id': '001', 'ativo': 'True'}
    return jsonify(campoT)

@app.route('/professor', methods=['GET'])
def professor():
    campoP = {'id': '001', 'nome': 'Antonio', 'idade': '42', 'turma_id': '001', 'data_nasc': '01/01/1991', 'nota_1sem': '5.5', 'nota_2sem': '5.5', 'media_fin': '5.5'}
    return jsonify(campoP)

#mosta que sou eu que estou rodando o codigo; é tipo uma verificação da maquina.
if __name__ == '__main__':
    app.run(debug=True)
