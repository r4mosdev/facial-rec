let webcam;
let canvas;
let capturedImageData = null;

document.addEventListener('DOMContentLoaded', function() {
    initializeWebcam();
    setupEventListeners();
});

async function initializeWebcam() {
    const video = document.getElementById('webcam');
    canvas = document.getElementById('canvas');
    
    try {
        const stream = await navigator.mediaDevices.getUserMedia({
            video: { facingMode: 'user' }
        });
        video.srcObject = stream;
    } catch (err) {
        showResult('Erro ao acessar a câmera: ' + err.message, 'error');
    }
}

function setupEventListeners() {
    const captureBtn = document.getElementById('captureBtn');
    captureBtn.addEventListener('click', capturePhoto);
}

function capturePhoto() {
    const video = document.getElementById('webcam');
    const context = canvas.getContext('2d');
    
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    context.drawImage(video, 0, 0);
    
    capturedImageData = canvas.toDataURL('image/jpeg');
    
    // Mostrar imagem capturada
    const img = document.getElementById('capturedImage');
    img.src = capturedImageData;
    img.style.display = 'block';
    
    // Enviar para reconhecimento
    sendForRecognition();
}

async function sendForRecognition() {
    showResult('Processando...', 'loading');
    
    try {
        const blob = await fetch(capturedImageData).then(res => res.blob());
        const formData = new FormData();
        formData.append('image', blob, 'capture.jpg');
        
        const response = await fetch('/recognize', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            if (data.matched) {
                showResult(
                    `✓ Face Reconhecida!<br>
                    Correspondência: ${data.best_match}<br>
                    Distância: ${data.distance.toFixed(4)}`,
                    'success'
                );
            } else {
                showResult(data.message, 'error');
            }
        } else {
            showResult('Erro: ' + data.message, 'error');
        }
    } catch (err) {
        showResult('Erro ao enviar imagem: ' + err.message, 'error');
    }
}

function showResult(message, type) {
    const resultBox = document.getElementById('result');
    resultBox.innerHTML = message;
    resultBox.className = 'result-box ' + type;
}
