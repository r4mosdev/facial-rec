from flask import Blueprint, render_template, request, jsonify
from app.services.faceRecognitionService import FaceRecognitionService
import os

bp = Blueprint('main', __name__)
face_service = FaceRecognitionService()

@bp.route('/')
def index():
    """Renderiza a página principal"""
    return render_template('index.html')

@bp.route('/about')
def about():
    """Renderiza a página sobre"""
    return render_template('about.html')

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

@bp.route('/register', methods=['POST'])
def register():
    """Endpoint para registrar um novo usuário"""
    try:
            # Espera 'name', 'email' e campo 'image' (capturada pela câmera)
            name = request.form.get('name')
            email = request.form.get('email')
            if 'image' not in request.files or not name or not email:
                return jsonify({'error': 'Nome, e-mail ou imagem não fornecidos'}), 400

            file = request.files['image']
            if file.filename == '':
                return jsonify({'error': 'Arquivo vazio'}), 400

            # Salvar temporariamente em temp/
            os.makedirs('temp', exist_ok=True)
            tmp_path = os.path.join('temp', file.filename)
            file.save(tmp_path)

            # Registrar usuário (serviço cuida de mover a imagem para reference_data/images/<id>/)
            from app.services.userRegistrationService import UserRegistrationService
            user_service = UserRegistrationService()
            result = user_service.register_user(name, email, tmp_path)

            return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/upload', methods=['POST'])
def upload():
    """Endpoint para upload de arquivos adicionais"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'Nenhum arquivo enviado'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'Arquivo vazio'}), 400
        
        # Salvar arquivo
        upload_folder = 'uploads'
        os.makedirs(upload_folder, exist_ok=True)
        filepath = os.path.join(upload_folder, file.filename)
        file.save(filepath)
        
        return jsonify({'status': 'success', 'message': 'Arquivo enviado com sucesso', 'filepath': filepath})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500