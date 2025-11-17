# Sistema de Reconhecimento Facial com DeepFace

Um aplicativo web para reconhecimento facial em tempo real usando Flask e DeepFace.

## 🚀 Funcionalidades

- ✅ Captura de foto pela webcam
- ✅ Reconhecimento facial em tempo real
- ✅ Comparação com banco de imagens de referência
- ✅ Interface web responsiva
- ✅ Suporte a múltiplos modelos de IA

## 📋 Pré-requisitos

- Python 3.8+
- Pip
- Webcam

## 🔧 Instalação

1. **Clone ou acesse o repositório:**
```bash
cd c:\Users\ramos\facialrec
```

2. **Crie um ambiente virtual:**
```bash
python -m venv venv
```

3. **Ative o ambiente virtual:**
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

## 📁 Estrutura do Projeto

```
facialrec/
├── app/
│   ├── __init__.py          # Application Factory
│   ├── routes.py            # Rotas da API
│   ├── services.py          # Lógica de reconhecimento
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── main.js
│   └── templates/
│       └── index.html
├── reference_images/        # Fotos de referência para reconhecimento
├── config.py                # Configurações
├── run.py                   # Ponto de entrada
├── requirements.txt         # Dependências
└── README.md
```

## 🎯 Como Usar

1. **Adicione imagens de referência:**
   - Coloque fotos das pessoas a reconhecer em `reference_images/`
   - Nomeie os arquivos de forma descritiva (ex: `joao.jpg`, `maria.png`)

2. **Inicie a aplicação:**
```bash
python run.py
```

3. **Acesse no navegador:**
```
http://localhost:5000
```

4. **Capture uma foto:**
   - Clique no botão "Capturar Foto"
   - O sistema irá reconhecer a face e comparar com as imagens de referência

## ⚙️ Configurações

Edite `config.py` para ajustar:

- `MODEL`: Modelo de IA (VGG-Face, Facenet, etc)
- `DISTANCE_METRIC`: Métrica de distância (cosine, euclidean)
- `THRESHOLD`: Limiar de reconhecimento (0-1)

## 📝 Modelos Disponíveis

- VGG-Face (recomendado para melhor precisão)
- Facenet
- Facenet512
- OpenFace
- DeepFace
- DeepID
- ArcFace
- Dlib

## 🔐 Segurança

- ⚠️ Nunca compartilhe `config.py` com chaves sensíveis
- ⚠️ Use HTTPS em produção
- ⚠️ Valide todas as entradas do usuário

## 📚 Referências

- [DeepFace Documentation](https://github.com/serengp/deepface)
- [Flask Documentation](https://flask.palletsprojects.com/)

## 📄 Licença

MIT

## 👨‍💻 Autor

Seu Nome

---

**Desenvolvido com ❤️ para reconhecimento facial**
