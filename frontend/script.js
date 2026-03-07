document.addEventListener('DOMContentLoaded', () => {
    const dropZone = document.getElementById('dropZone');
    const fileInput = document.getElementById('fileInput');
    const loadingSection = document.getElementById('loadingSection');
    const resultsSection = document.getElementById('resultsSection');
    const visualizerContainer = document.getElementById('visualizerContainer');
    const canvas = document.getElementById('waveform');
    const ctx = canvas.getContext('2d');
    const resetBtn = document.getElementById('resetBtn');

    let audioContext;
    let analyser;
    let dataArray;
    let animationId;

    // UI elements
    const predictedGenre = document.getElementById('predictedGenre');
    const confidenceValue = document.getElementById('confidenceValue');
    const confidenceBar = document.getElementById('confidenceBar');
    const predictionsList = document.getElementById('predictionsList');

    dropZone.addEventListener('click', () => fileInput.click());

    dropZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropZone.classList.add('drag-over');
    });

    dropZone.addEventListener('dragleave', () => {
        dropZone.classList.remove('drag-over');
    });

    dropZone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropZone.classList.remove('drag-over');
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            handleFile(files[0]);
        }
    });

    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length > 0) {
            handleFile(e.target.files[0]);
        }
    });

    resetBtn.addEventListener('click', () => {
        resultsSection.style.display = 'none';
        visualizerContainer.style.display = 'none';
        dropZone.style.display = 'block';
        if (animationId) cancelAnimationFrame(animationId);
    });

    function handleFile(file) {
        dropZone.style.display = 'none';
        loadingSection.style.display = 'block';

        // Start visualizer
        visualize(file);

        const formData = new FormData();
        formData.append('file', file);

        fetch('/api/predict', {
            method: 'POST',
            body: formData
        })
            .then(response => response.json())
            .then(data => {
                loadingSection.style.display = 'none';
                if (data.success) {
                    displayResults(data.result);
                } else {
                    alert('Error: ' + data.error);
                    resetBtn.click();
                }
            })
            .catch(error => {
                console.error('Error:', error);
                loadingSection.style.display = 'none';
                alert('An error occurred during analysis.');
                resetBtn.click();
            });
    }

    function displayResults(result) {
        resultsSection.style.display = 'block';
        predictedGenre.textContent = result.predicted_genre;

        const confidence = Math.round(result.confidence * 100);
        confidenceValue.textContent = `${confidence}%`;

        // Update circle progress
        const radius = 45;
        const circumference = 2 * Math.PI * radius;
        const offset = circumference - (result.confidence * circumference);
        confidenceBar.style.strokeDasharray = circumference;
        confidenceBar.style.strokeDashoffset = offset;

        // Display top 3
        predictionsList.innerHTML = '';
        result.top_3_predictions.forEach(pred => {
            const item = document.createElement('div');
            item.className = 'prediction-item';

            const confPercent = Math.round(pred.confidence * 100);

            item.innerHTML = `
                <span class="pred-name">${pred.genre}</span>
                <div class="pred-bar-container">
                    <div class="pred-bar-fill" style="width: ${confPercent}%"></div>
                </div>
                <span class="pred-value">${confPercent}%</span>
            `;
            predictionsList.appendChild(item);
        });
    }

    async function visualize(file) {
        visualizerContainer.style.display = 'block';
        const reader = new FileReader();

        reader.onload = async (e) => {
            const arrayBuffer = e.target.result;

            if (!audioContext) {
                audioContext = new (window.AudioContext || window.webkitAudioContext)();
            }

            const audioBuffer = await audioContext.decodeAudioData(arrayBuffer);
            const source = audioContext.createBufferSource();
            source.buffer = audioBuffer;

            analyser = audioContext.createAnalyser();
            analyser.fftSize = 256;
            source.connect(analyser);
            analyser.connect(audioContext.destination);

            const bufferLength = analyser.frequencyBinCount;
            dataArray = new Uint8Array(bufferLength);

            source.start(0);
            draw();

            source.onended = () => {
                cancelAnimationFrame(animationId);
            };
        };

        reader.readAsArrayBuffer(file);
    }

    function draw() {
        animationId = requestAnimationFrame(draw);
        analyser.getByteFrequencyData(dataArray);

        ctx.clearRect(0, 0, canvas.width, canvas.height);

        const barWidth = (canvas.width / dataArray.length) * 2.5;
        let x = 0;

        for (let i = 0; i < dataArray.length; i++) {
            const barHeight = dataArray[i] / 2;

            const r = 99 + (i * 2);
            const g = 102;
            const b = 241;

            ctx.fillStyle = `rgba(${r}, ${g}, ${b}, ${barHeight / 100})`;
            ctx.fillRect(x, canvas.height - barHeight, barWidth, barHeight);

            x += barWidth + 1;
        }
    }

    // Set canvas size
    function resizeCanvas() {
        canvas.width = visualizerContainer.clientWidth;
        canvas.height = visualizerContainer.clientHeight;
    }

    window.addEventListener('resize', resizeCanvas);
    resizeCanvas();
});
