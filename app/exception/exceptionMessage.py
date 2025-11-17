from enum import Enum


class ExceptionMessages(Enum):
    """Mensagens de exceção centralizadas do projeto de reconhecimento facial"""

    # ---- ERROS DE CÂMERA ----
    CAMERA_NOT_FOUND = "Câmera não encontrada no dispositivo"
    CAMERA_ACCESS_DENIED = "Permissão negada para acessar a câmera"
    CAMERA_STREAM_FAILED = "Falha ao abrir o stream de câmera"
    CAMERA_STREAM_CLOSED = "Stream de câmera foi fechado"
    CAMERA_RESOLUTION_INVALID = "Resolução de câmera inválida"

    # ---- ERROS DE IMAGEM ----
    IMAGE_NOT_FOUND = "Arquivo de imagem não encontrado"
    IMAGE_INVALID_FORMAT = "Formato de imagem inválido. Use: JPG, PNG, BMP"
    IMAGE_CORRUPTED = "Arquivo de imagem corrompido ou ilegível"
    IMAGE_EMPTY = "Arquivo de imagem vazio"
    IMAGE_SIZE_EXCEEDED = "Tamanho da imagem excede o limite máximo de 16MB"
    IMAGE_READ_FAILED = "Falha ao ler arquivo de imagem"
    IMAGE_NO_FACE_DETECTED = "Nenhuma face detectada na imagem"
    IMAGE_MULTIPLE_FACES = "Múltiplas faces detectadas na imagem. Esperado apenas uma"

    # ---- ERROS DE UPLOAD ----
    UPLOAD_NO_FILE = "Nenhum arquivo foi enviado"
    UPLOAD_EMPTY_FILE = "Arquivo enviado está vazio"
    UPLOAD_INVALID_FILENAME = "Nome de arquivo inválido"
    UPLOAD_SAVE_FAILED = "Falha ao salvar arquivo enviado"
    UPLOAD_INVALID_TYPE = "Tipo de arquivo não permitido"

    # ---- ERROS DE RECONHECIMENTO ----
    RECOGNITION_NOT_MATCHED = "Face não foi reconhecida nas imagens de referência"
    RECOGNITION_LOW_CONFIDENCE = "Confiança de reconhecimento muito baixa"
    RECOGNITION_NO_REFERENCE_IMAGES = "Nenhuma imagem de referência disponível"
    RECOGNITION_COMPARISON_FAILED = "Falha ao comparar faces"
    RECOGNITION_MODEL_NOT_LOADED = "Modelo de reconhecimento não foi carregado"
    RECOGNITION_PROCESSING_TIMEOUT = "Tempo limite de processamento excedido"
    RECOGNITION_MULTIPLE_MATCHES = "Múltiplas correspondências encontradas"

    # ---- ERROS DE CONFIGURAÇÃO ----
    CONFIG_INVALID_MODEL = "Modelo de IA configurado é inválido"
    CONFIG_INVALID_DISTANCE_METRIC = "Métrica de distância configurada é inválida"
    CONFIG_INVALID_THRESHOLD = "Limiar de confiança deve estar entre 0 e 1"
    CONFIG_REFERENCE_PATH_INVALID = "Caminho para imagens de referência é inválido"
    CONFIG_REFERENCE_PATH_NOT_EXISTS = "Pasta de imagens de referência não existe"

    # ---- ERROS DE BANCO DE DADOS ----
    DATABASE_CONNECTION_FAILED = "Falha ao conectar no banco de dados"
    DATABASE_QUERY_FAILED = "Falha ao executar consulta no banco de dados"
    DATABASE_RECORD_NOT_FOUND = "Registro não encontrado no banco de dados"
    DATABASE_DUPLICATE_RECORD = "Registro duplicado no banco de dados"
    DATABASE_INSERT_FAILED = "Falha ao inserir registro no banco de dados"
    DATABASE_UPDATE_FAILED = "Falha ao atualizar registro no banco de dados"
    DATABASE_DELETE_FAILED = "Falha ao deletar registro no banco de dados"

    # ---- ERROS DE SESSÃO ----
    SESSION_INVALID = "Sessão inválida ou expirada"
    SESSION_EXPIRED = "Sessão expirou. Faça login novamente"
    SESSION_CREATE_FAILED = "Falha ao criar sessão"
    SESSION_NOT_FOUND = "Sessão não encontrada"

    # ---- ERROS DE AUTENTICAÇÃO ----
    AUTH_INVALID_CREDENTIALS = "Credenciais inválidas"
    AUTH_USER_NOT_FOUND = "Usuário não encontrado"
    AUTH_USER_DISABLED = "Usuário desabilitado"
    AUTH_UNAUTHORIZED = "Acesso não autorizado"
    AUTH_TOKEN_INVALID = "Token de autenticação inválido"
    AUTH_TOKEN_EXPIRED = "Token de autenticação expirou"

    # ---- ERROS DE VALIDAÇÃO ----
    VALIDATION_EMPTY_FIELD = "Campo obrigatório vazio"
    VALIDATION_INVALID_EMAIL = "Endereço de email inválido"
    VALIDATION_INVALID_PASSWORD = "Senha não atende aos requisitos"
    VALIDATION_INVALID_INPUT = "Entrada inválida fornecida"
    VALIDATION_FIELD_REQUIRED = "Campo {0} é obrigatório"

    # ---- ERROS DE ARQUIVO ----
    FILE_NOT_FOUND = "Arquivo não encontrado: {0}"
    FILE_PERMISSION_DENIED = "Permissão negada ao acessar arquivo"
    FILE_ALREADY_EXISTS = "Arquivo já existe"
    FILE_WRITE_FAILED = "Falha ao escrever no arquivo"
    FILE_DELETE_FAILED = "Falha ao deletar arquivo"

    # ---- ERROS DE SISTEMA ----
    SYSTEM_GENERAL = "Erro geral do sistema"
    SYSTEM_INTERNAL = "Erro interno do servidor"
    SYSTEM_MEMORY_EXCEEDED = "Memória do sistema excedida"
    SYSTEM_DISK_SPACE_LOW = "Espaço em disco insuficiente"
    SYSTEM_TIMEOUT = "Operação expirou por limite de tempo"

    # ---- ERROS DE REDE ----
    NETWORK_CONNECTION_FAILED = "Falha na conexão de rede"
    NETWORK_TIMEOUT = "Tempo limite de conexão excedido"
    NETWORK_SERVER_UNAVAILABLE = "Servidor indisponível"
    NETWORK_INVALID_URL = "URL inválida fornecida"

    # ---- ERROS DE DEEPFACE ----
    DEEPFACE_MODEL_DOWNLOAD_FAILED = "Falha ao baixar modelo DeepFace"
    DEEPFACE_MODEL_LOADING_FAILED = "Falha ao carregar modelo DeepFace"
    DEEPFACE_TENSORFLOW_ERROR = "Erro ao processar com TensorFlow"
    DEEPFACE_FACE_DETECTION_FAILED = "Falha na detecção de face"
    DEEPFACE_EMBEDDING_FAILED = "Falha ao gerar embedding da face"

    # ---- ERROS DE API ----
    API_METHOD_NOT_ALLOWED = "Método HTTP não permitido"
    API_BAD_REQUEST = "Requisição inválida"
    API_NOT_FOUND = "Recurso não encontrado"
    API_INTERNAL_ERROR = "Erro interno da API"
    API_RATE_LIMIT_EXCEEDED = "Limite de requisições excedido"
    API_INVALID_JSON = "JSON inválido na requisição"

    # ---- AVISOS ----
    WARNING_LOW_IMAGE_QUALITY = "Qualidade da imagem é baixa, reconhecimento pode ser impreciso"
    WARNING_FACE_PARTIALLY_VISIBLE = "Face está parcialmente visível na imagem"
    WARNING_POOR_LIGHTING = "Iluminação insuficiente na imagem"
    WARNING_MULTIPLE_FACES_DETECTED = "Múltiplas faces detectadas, usando a primeira"

    # ---- MENSAGENS DE SUCESSO ----
    SUCCESS_FACE_RECOGNIZED = "Face reconhecida com sucesso"
    SUCCESS_FACE_VERIFIED = "Face verificada com sucesso"
    SUCCESS_IMAGE_UPLOADED = "Imagem enviada com sucesso"
    SUCCESS_REFERENCE_IMAGE_ADDED = "Imagem de referência adicionada com sucesso"
    SUCCESS_OPERATION_COMPLETED = "Operação concluída com sucesso"
    SUCCESS_LOGIN_SUCCESSFUL = "Login realizado com sucesso"
    SUCCESS_LOGOUT_SUCCESSFUL = "Logout realizado com sucesso"

    # ---- MENSAGENS INFORMATIVAS ----
    INFO_PROCESSING = "Processando imagem..."
    INFO_COMPARING_FACES = "Comparando faces..."
    INFO_LOADING_MODEL = "Carregando modelo de IA..."
    INFO_INITIALIZING_CAMERA = "Inicializando câmera..."
    INFO_PLEASE_WAIT = "Por favor, aguarde..."
    INFO_NO_MATCH_FOUND = "Nenhuma correspondência encontrada"
    INFO_CONFIDENCE_LEVEL = "Nível de confiança: {0}%"
    INFO_DISTANCE_SCORE = "Pontuação de distância: {0}"

    def get_message(self) -> str:
        """Retorna o valor da mensagem"""
        return self.value

    def format(self, *args) -> str:
        """Formata a mensagem com argumentos fornecidos"""
        return self.value.format(*args)
