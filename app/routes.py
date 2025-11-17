from flask import Blueprint, render_template, request, jsonify
from app.services.faceRecognitionService import FaceRecognitionService
import os

bp = Blueprint('main', __name__)
face_service = FaceRecognitionService()

@bp.route('/')
def index():
    """Renderiza a página principal"""
    return render_template('index.html')

@bp.route('/recognize', methods=['POST'])
def recognize():
    """Endpoint para reconhecer faces"""
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'Nenhuma imagem enviada'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'Arquivo vazio'}), 400
        
        # Salvar temporariamente
        filepath = os.path.join('temp', file.filename)
        os.makedirs('temp', exist_ok=True)
        file.save(filepath)
        
        # Reconhecer face
        result = face_service.recognize_face(filepath)
        
        # Limpar arquivo temporário
        if os.path.exists(filepath):
            os.remove(filepath)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
