# Aura: Advanced Music Genre Classification

Aura is a state-of-the-art music genre classification system that leverages Deep Learning (CNN) and traditional signal processing to identify musical genres with high precision.

<<<<<<< HEAD
## ✨ Features
- **Advanced ML**: Utilizes CNNs on Mel Spectrograms for deep audio pattern recognition.
- **Premium UI**: Modern, responsive glassmorphism interface with smooth animations.
- **Live Visualizer**: Real-time waveform visualization during audio playback.
- **Reorganized Core**: Clean, modular directory structure for easier development.
=======
<img width="1013" height="809" alt="Screenshot 2026-03-04 221053" src="https://github.com/user-attachments/assets/290f5d2e-ebad-448c-af1c-f7041a5647e0" />

## 🚀 Quick Start
>>>>>>> 8575434fd27a955d5c57e250f5542d8567a27306

## 🚀 Getting Started
1. **Setup**: Install requirements: `pip install -r requirements.txt`.
2. **Launch**: Run `python backend/app.py`.
3. **Explore**: Visit `http://localhost:5000`.

---

## 📋 Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
  - [Web Interface](#web-interface)
  - [Command Line](#command-line)
  - [API](#api)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Supported Formats](#supported-formats)
- [Technical Details](#technical-details)
- [Troubleshooting](#troubleshooting)
- [Requirements](#requirements)

---

## ✨ Features

### Advanced Feature Extraction
- **100+ audio features** including:
  - Spectral features (centroid, bandwidth, rolloff, flatness, contrast)
  - Temporal features (ZCR, RMS energy, tempogram, onset strength)
  - MFCC (20 coefficients with mean, std, variance)
  - Chroma features (12 coefficients)
  - Mel-spectrogram (64 bins)
  - Harmonic/percussive separation
  - Rhythm and tempo features

### Machine Learning
- **6 different classifiers**: SVM, Random Forest, Gradient Boosting, MLP, KNN
- **Ensemble voting classifier** for improved accuracy
- **5-fold cross-validation**
- **Automatic best model selection**
- Expected accuracy: **80-90%**

### Data Augmentation
- Pitch shifting (±2 semitones)
- Time stretching (0.8x - 1.2x)
- Noise injection
- **Result**: 2-3x more training samples

### Web Interface
- **Black & purple minimal aesthetic**
- Drag & drop file upload
- Real-time analysis
- Confidence scoring
- Batch processing
- Mobile responsive

### API
- RESTful endpoints
- JSON responses
- CORS enabled
- Batch classification support

---

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager
- 4GB RAM minimum (8GB recommended)

### Step-by-Step

#### Windows (Automated)
Double-click `setup.bat` or run:
```bash
setup.bat
```

#### Manual Installation
1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Verify installation:
```bash
python test_installation.py
```

---

## 💻 Usage

### Web Interface

1. **Start the server:**
```bash
python app.py
```

2. **Open browser:** http://localhost:5000

3. **Upload audio files:**
   - Drag & drop or click to browse
   - Supports single or multiple files
   - View predictions with confidence scores

### Command Line

1. **Add test files** to `test_audio/` folder

2. **Run classifier:**
```bash
python classify.py
```

3. **View results:**
```
File: song.mp3
Predicted Genre: rock
Confidence: 87.45%

Top 3 Predictions:
  1. rock: 87.45%
  2. metal: 8.32%
  3. pop: 4.23%
```

### API Endpoints

#### Single File Prediction
```bash
curl -X POST -F "file=@song.mp3" http://localhost:5000/api/predict
```

**Response:**
```json
{
  "success": true,
  "result": {
    "predicted_genre": "rock",
    "confidence": 0.8745,
    "top_3_predictions": [
      {"genre": "rock", "confidence": 0.8745},
      {"genre": "metal", "confidence": 0.0832},
      {"genre": "pop", "confidence": 0.0423}
    ]
  }
}
```

#### Batch Processing
```bash
curl -X POST -F "files[]=@song1.mp3" -F "files[]=@song2.mp3" http://localhost:5000/api/predict/batch
```

#### Get Supported Genres
```bash
curl http://localhost:5000/api/genres
```

---

## 📁 Project Structure

```
Music-Genre-Classification-of-Audio-Signals/
│
├─── Core Application Files
│   ├── app.py                      # Flask web server & API
│   ├── train_model.py              # Training pipeline script
│   ├── classify.py                 # Command-line classifier
│   ├── config.py                   # Configuration settings
│   ├── setup.bat                   # Windows setup script
│   └── test_installation.py        # Installation verification
│
├─── Source Code (src/)
│   ├── __init__.py
│   ├── feature_extractor.py        # Audio feature extraction (100+ features)
│   ├── dataset_generator.py        # Dataset creation with augmentation
│   ├── model_trainer.py            # Multi-model training & ensemble
│   └── classifier.py               # Prediction engine with confidence
│
├─── Web Interface
│   ├── templates/
│   │   └── index.html             # Main page (black & purple theme)
│   └── static/
│       ├── style.css              # Minimal aesthetic styling
│       └── script.js              # Interactive frontend logic
│
├─── Data Directories
│   ├── data/
│   │   ├── train/                 # Training audio files (by genre)
│   │   └── test/                  # Test audio files
│   ├── models/                    # Saved ML models (.pkl files)
│   ├── uploads/                   # Temporary file uploads
│   └── test_audio/                # CLI test files
│
├─── Configuration
│   ├── requirements.txt           # Python dependencies
│   └── .gitignore                 # Git ignore rules
│
└─── Documentation
    └── README.md                  # This file
```

---

## ⚙️ Configuration

Edit `config.py` to customize:

### Audio Settings
```python
SAMPLING_RATE = 22050  # Hz
DURATION = 30          # seconds
```

### Supported Genres
```python
GENRES = [
    'blues', 'classical', 'country', 'disco', 'hiphop',
    'jazz', 'metal', 'pop', 'reggae', 'rock'
]
```

### File Upload Limits
```python
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB
ALLOWED_EXTENSIONS = {'wav', 'mp3', 'flac', 'ogg'}
```

---

## 🎵 Supported Formats

### Audio Formats
- **WAV** - Uncompressed, best quality
- **MP3** - Compressed, most common
- **FLAC** - Lossless compression
- **OGG** - Open source compressed

### File Size Limit
- Maximum: **50MB** per file
- Recommended: **5-10MB** for faster processing

---

## 🔬 Technical Details

### Feature Extraction Pipeline

1. **Input**: Mono audio signal (22050 Hz, 30 seconds)
2. **Preprocessing**: Resample, normalize, trim silence
3. **Feature Extraction**:
   - Spectral: 11 features
   - Temporal: 4 features
   - MFCC: 60 features (20 × 3 statistics)
   - Chroma: 24 features (12 × 2 statistics)
   - Mel-spectrogram: 128 features (64 × 2 statistics)
   - Harmonic: 3 features
   - Rhythm: 4 features
4. **Output**: 100+ dimensional feature vector

### Training Pipeline

1. **Load Data**: Read audio files from `data/train/<genre>/`
2. **Augment**: Apply pitch shift, time stretch, noise injection
3. **Extract Features**: Process all audio files
4. **Scale**: Normalize features using StandardScaler
5. **Train Models**: Train 6 different classifiers
6. **Cross-Validate**: 5-fold validation for each model
7. **Create Ensemble**: Soft voting classifier
8. **Select Best**: Choose highest accuracy model
9. **Save**: Store trained model as `.pkl` file

### Models Used

| Model | Parameters | Purpose |
|-------|-----------|---------|
| SVM (RBF) | C=100, gamma=0.1 | Primary classifier |
| SVM (Poly) | C=50, degree=3 | Alternative kernel |
| Random Forest | 200 trees, max_depth=15 | Ensemble method |
| Gradient Boost | 150 estimators, lr=0.1 | Sequential learning |
| MLP Neural Net | 256→128→64 layers | Deep learning |
| KNN | n=5, distance weighting | Instance-based |

---

## 🐛 Troubleshooting

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Module Not Found
```bash
# Ensure you're in the project directory
cd Music-Genre-Classification-of-Audio-Signals
```

### Model Not Found
```bash
# Train the model first
python train_model.py
```

### Port 5000 Already in Use
Edit `app.py` line 119:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change port
```

### File Upload Fails
- Check file size (max 50MB)
- Verify file format (WAV, MP3, FLAC, OGG)
- Ensure `uploads/` directory exists

### Low Accuracy
- Add more training samples per genre (minimum 10)
- Ensure audio files are 30+ seconds
- Check genre distribution balance
- Verify audio quality

---

## 📊 Requirements

### Python Version
- Python 3.7 or higher
- Python 3.9 recommended

### Dependencies
```
numpy>=1.21.0          # Numerical computing
pandas>=1.3.0          # Data manipulation
librosa>=0.9.0         # Audio processing
scikit-learn>=1.0.0    # Machine learning
joblib>=1.1.0          # Model serialization
scipy>=1.7.0           # Scientific computing
flask>=2.0.0           # Web framework
flask-cors>=3.0.0      # CORS support
werkzeug>=2.0.0        # File handling
```

### Hardware
- **CPU**: Any modern multi-core processor
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 1GB free space
- **GPU**: Not required (CPU-only implementation)

---

## 🎯 Training Your Own Dataset

### 1. Prepare Training Data

Organize audio files by genre:
```
data/train/
├── blues/
│   ├── song1.wav
│   ├── song2.mp3
│   └── ...
├── classical/
│   ├── piece1.wav
│   └── ...
├── rock/
│   ├── track1.mp3
│   └── ...
└── ... (other genres)
```

### 2. Guidelines
- **Minimum 10 songs** per genre
- **30+ seconds** duration each
- **Consistent quality** across genres
- **Representative samples** of each genre

### 3. Run Training
```bash
python train_model.py
```

This will:
- Extract features from all audio files (~30-60 min)
- Apply data augmentation
- Train all 6 models
- Create ensemble classifier
- Save best model to `models/final_model.pkl`

---

## 📈 Performance Expectations

### Training Time
| Dataset Size | Estimated Time |
|-------------|----------------|
| 100 songs | ~10 minutes |
| 500 songs | ~30 minutes |
| 1000 songs | ~60 minutes |

### Prediction Speed
| Task | Time |
|------|------|
| Single file | <2 seconds |
| Batch (10 files) | <15 seconds |

### Accuracy Range
- **Typical**: 80-90%
- **Depends on**: Dataset quality, genre distinctiveness

---

## 🔒 Security

### File Validation
- File type checking
- Size limits (50MB max)
- Secure filename sanitization

### Automatic Cleanup
- Temporary files deleted after processing
- Upload directory cleaned regularly

### CORS Protection
- Configured for localhost by default
- Can be customized for production

---

## 🌐 Production Deployment

### Environment Variables
Create `.env` file:
```
FLASK_ENV=production
FLASK_DEBUG=False
MAX_CONTENT_LENGTH=52428800
```

### WSGI Server
Use Gunicorn or uWSGI:
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Database (Optional)
For user accounts and history:
```bash
pip install flask-sqlalchemy
```

---

## 📝 License

MIT License - Feel free to use this project for your needs.

---

## 🤝 Contributing

### Ways to Contribute
1. Add new feature extraction methods
2. Implement deep learning models (CNN, LSTM)
3. Improve web interface
4. Add more audio formats
5. Optimize performance

### Code Style
- No comments in code (self-documenting)
- Clear variable names
- Modular functions
- Error handling

---

## 📞 Support

### Common Issues

**Q: "No module named 'src'"**  
A: Run commands from the project root directory.

**Q: Model accuracy is low**  
A: Add more training samples and ensure balanced genre distribution.

**Q: Web app won't start**  
A: Check if port 5000 is available or change the port in `app.py`.

**Q: Features not extracting**  
A: Verify librosa installation: `pip show librosa`

---

## 🎉 Getting Started Checklist

- [ ] Install Python 3.7+
- [ ] Clone/download project
- [ ] Run `pip install -r requirements.txt`
- [ ] Run `python test_installation.py` to verify
- [ ] Add training data to `data/train/<genre>/`
- [ ] Run `python train_model.py`
- [ ] Run `python app.py`
- [ ] Open http://localhost:5000
- [ ] Upload test file
- [ ] Enjoy! 🎵

---

## 🔮 Future Enhancements

### Planned Features
- [ ] Deep learning models (CNN, LSTM)
- [ ] Audio visualization
- [ ] Playlist organization
- [ ] Similarity search
- [ ] Mood classification
- [ ] User accounts
- [ ] History tracking
- [ ] Mobile app

---

*Built with ❤️ using advanced ML techniques and modern web design*
