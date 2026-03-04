# How to Run the Music Genre Classification System

## ⚠️ IMPORTANT: Python Setup Required

Your system shows Python is installed from Microsoft Store but not fully configured.

---

## 🔧 Step 1: Fix Python Installation

### Option A: Install Python Properly (Recommended)

1. **Download Python:**
   - Go to https://www.python.org/downloads/
   - Download Python 3.9 or higher

2. **Install:**
   - Run the installer
   - ✅ CHECK "Add Python to PATH" during installation
   - Click "Install Now"

3. **Verify:**
   ```bash
   python --version
   pip --version
   ```

### Option B: Use Microsoft Store Python

1. Open Microsoft Store
2. Search for "Python 3.11"
3. Install it
4. Restart your terminal

---

## 📦 Step 2: Install Dependencies

Once Python is working, open a new terminal and run:

```bash
cd d:\Codes\Music-Genre-Classification-of-Audio-Signals
pip install -r requirements.txt
```

This will install:
- numpy
- pandas
- librosa
- scikit-learn
- joblib
- scipy
- flask
- flask-cors
- werkzeug

---

## ✅ Step 3: Test Installation

```bash
python scripts/test_installation.py
```

Expected output:
```
============================================================
MUSIC GENRE CLASSIFICATION - INSTALLATION TEST
============================================================

Testing imports...
✓ NumPy imported
✓ Pandas imported
✓ Librosa imported
✓ Scikit-learn imported
✓ Joblib imported
✓ Flask imported
✓ SciPy imported

All dependencies installed successfully!

Testing configuration...
✓ Config loaded
  - Sampling rate: 22050 Hz
  - Duration: 30s
  - Genres: 10

Testing source modules...
✓ Feature extractor loaded
✓ Dataset generator loaded
✓ Model trainer loaded
✓ Classifier loaded

============================================================
✓ ALL TESTS PASSED!

Your installation is working correctly.
You can now:
  1. Add training data and run: python train_model.py
  2. Start the web app with: python app.py
  3. Classify files with: python classify.py
============================================================
```

---

## 🎯 Step 4: Prepare Training Data

Create folders for each genre and add audio files:

```
data/train/
├── blues/
│   ├── song1.wav
│   ├── song2.mp3
│   └── ... (at least 10 songs)
├── classical/
│   ├── piece1.wav
│   └── ... (at least 10 songs)
├── rock/
│   ├── track1.mp3
│   └── ... (at least 10 songs)
└── ... (all 10 genres)
```

**Supported formats:** WAV, MP3, FLAC, OGG  
**Minimum:** 10 songs per genre  
**Duration:** 30+ seconds each

---

## 🤖 Step 5: Train the Model

```bash
python scripts/train_model.py
```

This will:
1. Extract features from all audio files
2. Apply data augmentation
3. Train 6 different ML models
4. Create ensemble classifier
5. Save best model automatically

**Time:** 30-60 minutes depending on dataset size

**Expected output:**
```
============================================================
MUSIC GENRE CLASSIFICATION - TRAINING PIPELINE
============================================================

Step 1: Generating Dataset...
Extracting features from training data...
Dataset saved to dataset.csv
Total samples: 500
Number of features: 134

============================================================

Step 2: Training Models...

Training individual models...
Training svm_rbf...
svm_rbf - Accuracy: 0.8500, CV: 0.8400
Training svm_poly...
svm_poly - Accuracy: 0.8200, CV: 0.8100
Training random_forest...
random_forest - Accuracy: 0.8700, CV: 0.8600
Training gradient_boost...
gradient_boost - Accuracy: 0.8800, CV: 0.8700
Training mlp...
mlp - Accuracy: 0.8600, CV: 0.8500
Training knn...
knn - Accuracy: 0.8300, CV: 0.8200

Best individual model: gradient_boost

Ensemble Model Accuracy: 0.8900
Best Individual Model Accuracy: 0.8800

Using Ensemble Model for predictions

Models saved successfully!

============================================================
TRAINING COMPLETED SUCCESSFULLY!
============================================================

Final Model Accuracy: 89.00%
```

---

## 🌐 Step 6: Run Web Application

```bash
python app.py
```

**Expected output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://0.0.0.0:5000
 * Press CTRL+C to quit
```

Then open your browser to: **http://localhost:5000**

You'll see the beautiful black & purple interface where you can:
- Drag & drop audio files
- Get instant genre predictions
- See confidence scores
- Process multiple files at once

---

## 💻 Step 7: Command Line Classification (Optional)

Add test files to `test_audio/` folder:

```bash
python scripts/classify.py
```

**Expected output:**
```
============================================================
MUSIC GENRE CLASSIFICATION - PREDICTION
============================================================

Found 3 file(s) to classify

------------------------------------------------------------
File: song1.mp3
Predicted Genre: rock
Confidence: 87.45%

Top 3 Predictions:
  1. rock: 87.45%
  2. metal: 8.32%
  3. pop: 4.23%

------------------------------------------------------------
File: song2.wav
Predicted Genre: jazz
Confidence: 92.10%

Top 3 Predictions:
  1. jazz: 92.10%
  2. blues: 5.20%
  3. classical: 2.70%

============================================================
Classification complete!
```

---

## 🐛 Troubleshooting

### "Python was not found"
- Install Python from python.org (not Microsoft Store)
- Make sure to check "Add to PATH" during installation
- Restart your terminal after installation

### "ModuleNotFoundError"
```bash
pip install -r requirements.txt --upgrade
```

### "No module named 'src'"
- Make sure you're in the project directory
- Run: `cd d:\Codes\Music-Genre-Classification-of-Audio-Signals`

### Port 5000 already in use
Edit `app.py` line 119 and change the port:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change to 5001
```

### Training takes too long
- Reduce number of training files temporarily
- Lower duration in `config.py` from 30 to 15 seconds
- Use fewer genres initially

---

## 📞 Quick Reference

| Task | Command |
|------|---------|
| Test installation | `python scripts/test_installation.py` |
| Train model | `python scripts/train_model.py` |
| Run web app | `python app.py` |
| Classify files | `python scripts/classify.py` |
| Install deps | `pip install -r requirements.txt` |

---

## ✅ Success Checklist

- [ ] Python 3.7+ installed and working
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Installation test passed
- [ ] Training data prepared (10+ songs per genre)
- [ ] Model trained successfully
- [ ] Web app running on http://localhost:5000
- [ ] Successfully classified a test file

---

## 🎉 You're Ready!

Once Python is properly installed, follow the steps above and you'll have your music genre classification system running in no time!

For more details, see the main **README.md** file.
