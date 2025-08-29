from flask import Blueprint, jsonify, request
from src.models.tarefa import Tarefa, db

tarefa_bp = Blueprint('tarefa', __name__)

@tarefa_bp.route('/tarefas', methods=['GET'])
def get_tarefas():
    """Listar todas as tarefas"""
    tarefas = Tarefa.query.all()
    return jsonify([tarefa.to_dict() for tarefa in tarefas])

@tarefa_bp.route('/tarefas', methods=['POST'])
def create_tarefa():
    """Criar uma nova tarefa"""
    data = request.json
    
    # Validação básica
    if not data or 'titulo' not in data:
        return jsonify({'error': 'Título é obrigatório'}), 400
    
    # Validar status se fornecido
    status = data.get('status', 'pendente')
    if status not in ['pendente', 'concluida']:
        return jsonify({'error': 'Status deve ser "pendente" ou "concluida"'}), 400
    
    tarefa = Tarefa(
        titulo=data['titulo'],
        descricao=data.get('descricao', ''),
        status=status
    )
    
    db.session.add(tarefa)
    db.session.commit()
    return jsonify(tarefa.to_dict()), 201

@tarefa_bp.route('/tarefas/<int:tarefa_id>', methods=['GET'])
def get_tarefa(tarefa_id):
    """Obter uma tarefa específica"""
    tarefa = Tarefa.query.get_or_404(tarefa_id)
    return jsonify(tarefa.to_dict())

@tarefa_bp.route('/tarefas/<int:tarefa_id>', methods=['PUT'])
def update_tarefa(tarefa_id):
    """Atualizar uma tarefa existente"""
    tarefa = Tarefa.query.get_or_404(tarefa_id)
    data = request.json
    
    if not data:
        return jsonify({'error': 'Dados não fornecidos'}), 400
    
    # Validar status se fornecido
    if 'status' in data and data['status'] not in ['pendente', 'concluida']:
        return jsonify({'error': 'Status deve ser "pendente" ou "concluida"'}), 400
    
    # Atualizar campos
    tarefa.titulo = data.get('titulo', tarefa.titulo)
    tarefa.descricao = data.get('descricao', tarefa.descricao)
    tarefa.status = data.get('status', tarefa.status)
    
    db.session.commit()
    return jsonify(tarefa.to_dict())

@tarefa_bp.route('/tarefas/<int:tarefa_id>', methods=['DELETE'])
def delete_tarefa(tarefa_id):
    """Remover uma tarefa"""
    tarefa = Tarefa.query.get_or_404(tarefa_id)
    db.session.delete(tarefa)
    db.session.commit()
    return '', 204

