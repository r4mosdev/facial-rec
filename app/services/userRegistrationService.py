import os
import uuid
import json
import shutil
from datetime import datetime
import numpy as np
from deepface import DeepFace
from config import Config


class UserRegistrationService:
    """Serviço para registro de usuários.

    Fluxo:
    - Gera um UUID para o usuário
    - Cria pasta em reference_data/images/<id>/ e salva a(s) imagem(ns)
    - Gera embedding usando DeepFace.represent
    - Persiste metadata em reference_data/users.json
    - Persiste profile (embedding + metadados) em reference_data/profile/<id>.json
    """

    def __init__(self,
                 users_file='reference_data/users.json',
                 images_root='reference_data/images',
                 profile_root='reference_data/profile'):
        self.users_file = users_file
        self.images_root = images_root
        self.profile_root = profile_root

        # Criar diretórios se necessário
        os.makedirs(self.images_root, exist_ok=True)
        os.makedirs(self.profile_root, exist_ok=True)

        # Garantir que o arquivo users.json exista
        if not os.path.exists(self.users_file):
            with open(self.users_file, 'w', encoding='utf-8') as f:
                json.dump([], f, indent=2)

    def _read_users(self):
        with open(self.users_file, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _write_users(self, users):
        with open(self.users_file, 'w', encoding='utf-8') as f:
            json.dump(users, f, indent=2, ensure_ascii=False)

    def register_user(self, name: str, email: str, image_path: str):
        """Registra um novo usuário.

        Args:
            name: nome do usuário
            email: e-mail do usuário
            image_path: caminho temporário para a imagem enviada pela câmera

        Returns:
            dict: resultado contendo id do usuário em caso de sucesso
        """
        try:
            users = self._read_users()

            # Checar duplicidade por email
            if any(u.get('email') == email for u in users if u.get('email')):
                return {'status': 'error', 'message': 'E-mail já cadastrado'}

            # Gerar identificador único
            user_id = str(uuid.uuid4())

            # Pasta de imagens do usuário
            user_img_dir = os.path.join(self.images_root, user_id)
            os.makedirs(user_img_dir, exist_ok=True)

            # Mover/imprimir imagem para pasta do usuário
            filename = os.path.basename(image_path)
            # Normalizar nome (timestamp) para evitar colisões
            ts = datetime.utcnow().strftime('%Y%m%d%H%M%S')
            dest_name = f"{ts}_{filename}"
            dest_path = os.path.join(user_img_dir, dest_name)
            shutil.move(image_path, dest_path)

            # Gerar embedding com DeepFace
            representation = DeepFace.represent(
                img_path=dest_path,
                model_name=Config.MODEL,
                enforce_detection=False
            )

            # represent pode retornar lista ou array, normalizar
            if isinstance(representation, list) and len(representation) > 0 and isinstance(representation[0], (list, tuple, np.ndarray)):
                emb = np.array(representation[0]).astype(float)
            else:
                emb = np.array(representation).astype(float)

            emb_list = emb.tolist()

            # Montar profile e persistir
            profile = {
                'id': user_id,
                'name': name,
                'email': email,
                'model': Config.MODEL,
                'distance_metric': Config.DISTANCE_METRIC,
                'embedding': emb_list,
                'images': [os.path.relpath(dest_path).replace('\\', '/')],
                'created_at': datetime.utcnow().isoformat() + 'Z'
            }

            profile_path = os.path.join(self.profile_root, f"{user_id}.json")
            with open(profile_path, 'w', encoding='utf-8') as f:
                json.dump(profile, f, indent=2, ensure_ascii=False)

            # Atualizar users.json
            users.append({
                'id': user_id,
                'name': name,
                'email': email,
                'profile_path': os.path.relpath(profile_path).replace('\\', '/'),
                'images': profile['images'],
                'created_at': profile['created_at']
            })

            self._write_users(users)

            return {'status': 'success', 'id': user_id, 'profile': profile}

        except Exception as e:
            return {'status': 'error', 'message': str(e)}

    def load_all_profiles(self):
        """Retorna todos os perfis salvos (utilitário)."""
        profiles = []
        for fname in os.listdir(self.profile_root):
            if fname.lower().endswith('.json'):
                full = os.path.join(self.profile_root, fname)
                try:
                    with open(full, 'r', encoding='utf-8') as f:
                        profiles.append(json.load(f))
                except Exception:
                    continue
        return profiles