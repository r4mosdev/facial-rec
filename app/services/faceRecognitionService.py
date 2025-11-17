import os
import json
import numpy as np
from deepface import DeepFace
from config import Config


def _cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    denom = (np.linalg.norm(a) * np.linalg.norm(b)) + 1e-10
    return float(np.dot(a, b) / denom)


def _euclidean_distance(a: np.ndarray, b: np.ndarray) -> float:
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    return float(np.linalg.norm(a - b))


class FaceRecognitionService:
    """Serviço de reconhecimento facial usando embeddings persistidos.

    Estrutura em memória:
      - self.user_profiles: dict[id] -> { 'name','email','images', 'embeddings': [np.array,...] }

    A lógica de reconhecimento gera o embedding da imagem de entrada e compara
    com todos os embeddings carregados, retornando o melhor usuário (se houver match)
    de acordo com a métrica e limiar configurados em `config.Config`.
    """

    def __init__(self, profile_root: str = 'reference_data/profile'):
        self.model = Config.MODEL
        self.distance_metric = Config.DISTANCE_METRIC
        self.threshold = Config.THRESHOLD
        self.profile_root = profile_root

        # Mapeamento id -> profile
        self.user_profiles = {}

        # Carregar todos os perfis existentes
        if os.path.exists(self.profile_root):
            for fname in os.listdir(self.profile_root):
                if not fname.lower().endswith('.json'):
                    continue
                full = os.path.join(self.profile_root, fname)
                try:
                    with open(full, 'r', encoding='utf-8') as f:
                        p = json.load(f)
                        uid = p.get('id')
                        if not uid:
                            continue

                        # embeddings podem ser um array único ou listas (permitir compatibilidade)
                        embeddings = []
                        if 'embeddings' in p and isinstance(p['embeddings'], list):
                            for e in p['embeddings']:
                                embeddings.append(np.array(e, dtype=float))
                        elif 'embedding' in p and p.get('embedding'):
                            embeddings.append(np.array(p['embedding'], dtype=float))

                        if not embeddings:
                            continue

                        self.user_profiles[uid] = {
                            'id': uid,
                            'name': p.get('name'),
                            'email': p.get('email'),
                            'images': p.get('images', []),
                            'embeddings': embeddings
                        }
                except Exception:
                    # ignorar perfil inválido
                    continue

    def reload_profiles(self):
        """Força recarregamento dos perfis do disco."""
        self.user_profiles = {}
        if os.path.exists(self.profile_root):
            for fname in os.listdir(self.profile_root):
                if not fname.lower().endswith('.json'):
                    continue
                full = os.path.join(self.profile_root, fname)
                try:
                    with open(full, 'r', encoding='utf-8') as f:
                        p = json.load(f)
                        uid = p.get('id')
                        if not uid:
                            continue
                        embeddings = []
                        if 'embeddings' in p and isinstance(p['embeddings'], list):
                            for e in p['embeddings']:
                                embeddings.append(np.array(e, dtype=float))
                        elif 'embedding' in p and p.get('embedding'):
                            embeddings.append(np.array(p['embedding'], dtype=float))
                        if not embeddings:
                            continue
                        self.user_profiles[uid] = {
                            'id': uid,
                            'name': p.get('name'),
                            'email': p.get('email'),
                            'images': p.get('images', []),
                            'embeddings': embeddings
                        }
                except Exception:
                    continue

    def _compare_embedding(self, emb_in: np.ndarray, emb_ref: np.ndarray) -> dict:
        """Compara dois embeddings retornando distância e similaridade.

        Retorna dict com 'distance' e 'similarity' (onde maior similarity = mais parecido).
        """
        if self.distance_metric.lower() in ('cosine', 'cosine_similarity'):
            similarity = _cosine_similarity(emb_in, emb_ref)
            distance = 1.0 - similarity
            return {'distance': distance, 'similarity': similarity}
        else:
            # tratar demais métricas como distância euclidiana
            distance = _euclidean_distance(emb_in, emb_ref)
            # normalizar similaridade para (0,1] como 1/(1+distance)
            similarity = 1.0 / (1.0 + distance)
            return {'distance': distance, 'similarity': similarity}

    def recognize_face(self, image_path: str) -> dict:
        """Reconhece a face da imagem, comparando com todos os embeddings carregados.

        Resultado contém:
          - status
          - matched (bool)
          - best_match: {id,name,email,images,similarity,distance}
          - candidates: lista por usuário com melhor similarity/distance
        """
        try:
            if not self.user_profiles:
                return {'status': 'error', 'message': 'Nenhum perfil carregado para comparação'}

            # Gerar embedding da imagem de entrada
            representation = DeepFace.represent(
                img_path=image_path,
                model_name=self.model,
                enforce_detection=False
            )

            if isinstance(representation, list) and len(representation) > 0 and isinstance(representation[0], (list, tuple, np.ndarray)):
                emb_in = np.array(representation[0], dtype=float)
            else:
                emb_in = np.array(representation, dtype=float)

            candidates = []
            # Para cada usuário, comparar com todos os seus embeddings e escolher o melhor
            for uid, p in self.user_profiles.items():
                best = None
                for emb_ref in p['embeddings']:
                    cmp = self._compare_embedding(emb_in, emb_ref)
                    # escolher melhor: maior similarity
                    if best is None or cmp['similarity'] > best['similarity']:
                        best = cmp

                if best is None:
                    continue

                candidates.append({
                    'id': uid,
                    'name': p.get('name'),
                    'email': p.get('email'),
                    'images': p.get('images', []),
                    'distance': best['distance'],
                    'similarity': best['similarity']
                })

            # Determinar melhor candidato global (maior similarity)
            if not candidates:
                return {'status': 'success', 'matched': False, 'message': 'Nenhum candidato disponível', 'candidates': []}

            best_global = max(candidates, key=lambda x: x['similarity'])

            # Decidir se é match de acordo com métrica
            is_match = False
            if self.distance_metric.lower() in ('cosine', 'cosine_similarity'):
                is_match = best_global['similarity'] >= float(self.threshold)
            else:
                # para métricas de distância, threshold é interpretado como máximo distance
                try:
                    is_match = best_global['distance'] <= float(self.threshold)
                except Exception:
                    is_match = False

            return {
                'status': 'success',
                'matched': bool(is_match),
                'best_match': best_global,
                'candidates': sorted(candidates, key=lambda x: x['similarity'], reverse=True)
            }

        except Exception as e:
            return {'status': 'error', 'message': str(e)}
