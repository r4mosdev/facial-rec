from deepface import DeepFace
import os
from config import Config

class FaceRecognitionService:
    """Serviço de reconhecimento facial usando DeepFace"""
    
    def __init__(self):
        self.reference_path = Config.REFERENCE_IMAGES_PATH
        self.models = ["VGG-Face", "Facenet", "Facenet512", "OpenFace", "DeepFace", "DeepID", "ArcFace", "Dlib"]
        self.model = Config.MODEL
        self.distance_metric = Config.DISTANCE_METRIC
        self.threshold = Config.THRESHOLD
    
    def recognize_face(self, image_path):
        """
        Reconhece uma face na imagem fornecida
        Compara com as imagens de referência
        """
        try:
            results = []
            
            # Listar todas as imagens de referência
            reference_images = [f for f in os.listdir(self.reference_path) 
                              if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
            
            if not reference_images:
                return {'status': 'error', 'message': 'Nenhuma imagem de referência encontrada'}
            
            for ref_image in reference_images:
                ref_path = os.path.join(self.reference_path, ref_image)
                
                try:
                    # Comparar faces
                    result = DeepFace.verify(
                        img1_path=image_path,
                        img2_path=ref_path,
                        model_name=self.model,
                        distance_metric=self.distance_metric,
                        enforce_detection=False
                    )
                    
                    results.append({
                        'reference_image': ref_image,
                        'verified': result['verified'],
                        'distance': result['distance'],
                        'threshold': self.threshold
                    })
                
                except Exception as e:
                    results.append({
                        'reference_image': ref_image,
                        'error': str(e)
                    })
            
            # Encontrar a melhor correspondência
            verified_results = [r for r in results if r.get('verified') == True]
            
            if verified_results:
                best_match = min(verified_results, key=lambda x: x['distance'])
                return {
                    'status': 'success',
                    'matched': True,
                    'best_match': best_match['reference_image'],
                    'distance': best_match['distance'],
                    'all_results': results
                }
            else:
                return {
                    'status': 'success',
                    'matched': False,
                    'message': 'Face não reconhecida',
                    'all_results': results
                }
        
        except Exception as e:
            return {'status': 'error', 'message': str(e)}
