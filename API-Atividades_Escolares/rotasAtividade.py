from flask import Blueprint, request, jsonify
from datetime import date, datetime
from config import db
from modelAtividade import (
    AtividadeNaoEncontrada,
    model_post_atividade,
    model_get_atividade,
    model_get_atividade_id,
    model_put_atividade,
    model_delete_atividade
)

atividade = Blueprint('atividade', __name__)

@atividade.route("/atividade", methods=["POST"])
def post_atividade():
    try:
        dados_atividade = request.json
        print(f"dados coletados: {dados_atividade}")
        resposta, status_code = model_post_atividade(dados_atividade)
        return jsonify(resposta), status_code
    except Exception as e:
        return jsonify({"erro": f"Erro inseperado ao criar atividade: {str(e)}"}), 500
    

@atividade.route("/atividade", methods=["GET"])
def get_atividade():
    try:
        atividades = model_get_atividade()
        return jsonify(atividades)
    except Exception as e:
        return jsonify({"erro": f"Erro inesperado ao listar as atividades: {str(e)}"}), 500
    
@atividade.route("/atividade/<int:id_atividade>", methods=["GET"])
def get_atividade_por_id(id_atividade):
    try:
        atividades = model_get_atividade_id(id_atividade)
        return jsonify(atividades)
    except AtividadeNaoEncontrada:
        return jsonify({"erro": f"Atividade não encontrada!"}), 404
    except Exception as e:
        return jsonify({"erro": f"Erro inesperado ao buscar atividade: {str(e)}"}), 500
    

@atividade.route("/atividade/<int:id_atividade>", methods=["PUT"])
def put_atividade(id_atividade):
    dados_atividade = request.json
    try:
        atividade_atualizada = model_put_atividade(id_atividade, dados_atividade)
        return jsonify({"mensagem": "Atividade atualizada com sucesso!"}), 200
    except AtividadeNaoEncontrada:
        return jsonify({"erro": "Atividade não encontrada!"}), 404
    except Exception as e:
        return jsonify({"erro": f"Erro inesperado ao atualizar atividade: {str(e)}"}), 500
    

@atividade.route("/atividade/<int:id_atividade>", methods=["DELETE"])
def delete_atividade(id_atividade):
    try:
        model_delete_atividade(id_atividade)
        return jsonify({"mensagem": "Atividade deletada com sucesso!"}), 200
    except AtividadeNaoEncontrada:
        return jsonify({"erro": f"Atividade não encontrada!"}), 404
    except Exception as e:
        return jsonify({"erro": f"Erro inesperado ao deletar atividade: {str(e)}"}), 500
    