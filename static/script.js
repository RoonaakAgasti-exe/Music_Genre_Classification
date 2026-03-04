const dropZone = document.getElementById('dropZone');
const fileInput = document.getElementById('fileInput');
const loadingSection = document.getElementById('loadingSection');
const resultsSection = document.getElementById('resultsSection');
const predictedGenreEl = document.getElementById('predictedGenre');
const confidenceBarEl = document.getElementById('confidenceBar');
const confidenceValueEl = document.getElementById('confidenceValue');
const predictionsListEl = document.getElementById('predictionsList');

const batchDropZone = document.getElementById('batchDropZone');
const batchFileInput = document.getElementById('batchFileInput');
const batchResults = document.getElementById('batchResults');

dropZone.addEventListener('click', () => fileInput.click());

dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.style.borderColor = '#d400ff';
    dropZone.style.transform = 'translateY(-3px)';
});

dropZone.addEventListener('dragleave', () => {
    dropZone.style.borderColor = '#5a1a8a';
    dropZone.style.transform = 'translateY(0)';
});

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.style.borderColor = '#5a1a8a';
    dropZone.style.transform = 'translateY(0)';
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        uploadFile(files[0]);
    }
});

fileInput.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        uploadFile(e.target.files[0]);
    }
});

batchDropZone.addEventListener('click', () => batchFileInput.click());

batchDropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    batchDropZone.style.borderColor = '#d400ff';
    batchDropZone.style.transform = 'translateY(-3px)';
});

batchDropZone.addEventListener('dragleave', () => {
    batchDropZone.style.borderColor = '#5a1a8a';
    batchDropZone.style.transform = 'translateY(0)';
});

batchDropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    batchDropZone.style.borderColor = '#5a1a8a';
    batchDropZone.style.transform = 'translateY(0)';
    
    const files = Array.from(e.dataTransfer.files);
    if (files.length > 0) {
        uploadBatchFiles(files);
    }
});

batchFileInput.addEventListener('change', (e) => {
    const files = Array.from(e.target.files);
    if (files.length > 0) {
        uploadBatchFiles(files);
    }
});

async function uploadFile(file) {
    const formData = new FormData();
    formData.append('file', file);

    showLoading();
    hideResults();

    try {
        const response = await fetch('/api/predict', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.success) {
            displayResults(data.result);
        } else {
            alert('Error: ' + data.error);
        }
    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred while processing the file');
    } finally {
        hideLoading();
    }
}

async function uploadBatchFiles(files) {
    const formData = new FormData();
    files.forEach(file => {
        formData.append('files[]', file);
    });

    showLoading();
    batchResults.innerHTML = '';
    batchResults.style.display = 'none';

    try {
        const response = await fetch('/api/predict/batch', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.success) {
            displayBatchResults(data.results);
        } else {
            alert('Error: ' + data.error);
        }
    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred while processing the files');
    } finally {
        hideLoading();
    }
}

function showLoading() {
    loadingSection.style.display = 'block';
    resultsSection.style.display = 'none';
}

function hideLoading() {
    loadingSection.style.display = 'none';
}

function hideResults() {
    resultsSection.style.display = 'none';
}

function displayResults(result) {
    predictedGenreEl.textContent = result.predicted_genre;
    
    const confidence = Math.round(result.confidence * 100);
    confidenceBarEl.style.width = `${confidence}%`;
    confidenceValueEl.textContent = `${confidence}%`;
    
    predictionsListEl.innerHTML = '';
    
    result.top_3_predictions.forEach((prediction, index) => {
        const predictionItem = document.createElement('div');
        predictionItem.className = 'prediction-item';
        
        const rankLabels = ['1st', '2nd', '3rd'];
        
        predictionItem.innerHTML = `
            <div class="prediction-info">
                <span class="prediction-rank">${rankLabels[index]}</span>
                <span class="prediction-genre">${prediction.genre}</span>
            </div>
            <span class="prediction-confidence">${Math.round(prediction.confidence * 100)}%</span>
        `;
        
        predictionsListEl.appendChild(predictionItem);
    });
    
    resultsSection.style.display = 'block';
}

function displayBatchResults(results) {
    batchResults.innerHTML = '';
    
    results.forEach(result => {
        const resultItem = document.createElement('div');
        resultItem.className = 'batch-result-item';
        
        if (result.error) {
            resultItem.innerHTML = `
                <span class="batch-file-name">${result.file}</span>
                <span style="color: #ff4444;">Error: ${result.error}</span>
            `;
        } else {
            const confidence = Math.round(result.confidence * 100);
            resultItem.innerHTML = `
                <span class="batch-file-name">${result.file}</span>
                <div class="batch-result">
                    <span style="color: #d400ff; font-weight: 600;">${result.predicted_genre}</span>
                    <span style="color: #a0a0a0;">(${confidence}%)</span>
                </div>
            `;
        }
        
        batchResults.appendChild(resultItem);
    });
    
    batchResults.style.display = 'block';
}
