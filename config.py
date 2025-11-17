import os

class Config:
    """Configurações da aplicação"""
    
    # Flask
    DEBUG = True
    SECRET_KEY = 'sua-chave-secreta-aqui'
    
    # DeepFace
    MODEL = 'VGG-Face'  # Opções: VGG-Face, Facenet, Facenet512, OpenFace, DeepFace, DeepID, ArcFace, Dlib
    DISTANCE_METRIC = 'cosine'  # Opções: cosine, euclidean, euclidean_l2
    THRESHOLD = 0.6  # Limiar para considerar uma face como correspondência
    
    # Caminhos
    REFERENCE_IMAGES_PATH = os.path.join(os.path.dirname(__file__), 'reference_images')
    UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'uploads')
    
    # Limites
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max
