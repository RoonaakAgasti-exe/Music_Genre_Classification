from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
import os
from pathlib import Path
from werkzeug.utils import secure_filename
from core.classifier import MusicClassifier
from core.cnn_classifier import CNNClassifier
from config import Config
import numpy as np

app = Flask(__name__, 
            static_folder='../frontend', 
            static_url_path='',
            template_folder='../frontend')
CORS(app)

app.config['UPLOAD_FOLDER'] = Config.UPLOAD_DIR
app.config['MAX_CONTENT_LENGTH'] = Config.MAX_FILE_SIZE

os.makedirs(Config.UPLOAD_DIR, exist_ok=True)
os.makedirs(Config.MODELS_DIR, exist_ok=True)

classifier = None
cnn_classifier = None

try:
    classifier = MusicClassifier()
    cnn_classifier = CNNClassifier()
except Exception as e:
    print(f"Warning: Could not load models. Error: {e}")


def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/<path:path>')
def send_static(path):
    return send_from_directory('../frontend', path)


@app.route('/api/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'File type not allowed'}), 400
    
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    
    try:
        # Prefer CNN if available, else fallback to traditional
        try:
            result = cnn_classifier.predict(filepath)
        except Exception as e:
            print(f"CNN failed, falling back: {e}")
            result = classifier.predict(filepath)
        
        os.remove(filepath)
        
        return jsonify({
            'success': True,
            'result': result
        })
    
    except Exception as e:
        if os.path.exists(filepath):
            os.remove(filepath)
        return jsonify({'error': str(e)}), 500


@app.route('/api/predict/batch', methods=['POST'])
def predict_batch():
    if 'files[]' not in request.files:
        return jsonify({'error': 'No files uploaded'}), 400
    
    files = request.files.getlist('files[]')
    
    if not files or all(file.filename == '' for file in files):
        return jsonify({'error': 'No files selected'}), 400
    
    results = []
    
    for file in files:
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            try:
                result = classifier.predict(filepath)
                result['file'] = filename
                results.append(result)
                os.remove(filepath)
            except Exception as e:
                results.append({
                    'file': filename,
                    'error': str(e)
                })
                if os.path.exists(filepath):
                    os.remove(filepath)
    
    return jsonify({
        'success': True,
        'results': results
    })


@app.route('/api/genres', methods=['GET'])
def get_genres():
    return jsonify({
        'genres': Config.GENRES
    })


@app.errorhandler(413)
def too_large(e):
    return jsonify({'error': 'File too large. Maximum size is 50MB'}), 413


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
