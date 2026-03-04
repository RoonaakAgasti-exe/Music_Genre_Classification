import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))


def test_imports():
    print("Testing imports...")
    
    try:
        import numpy
        print("✓ NumPy imported")
    except ImportError as e:
        print(f"✗ NumPy failed: {e}")
        return False
    
    try:
        import pandas
        print("✓ Pandas imported")
    except ImportError as e:
        print(f"✗ Pandas failed: {e}")
        return False
    
    try:
        import librosa
        print("✓ Librosa imported")
    except ImportError as e:
        print(f"✗ Librosa failed: {e}")
        return False
    
    try:
        import sklearn
        print("✓ Scikit-learn imported")
    except ImportError as e:
        print(f"✗ Scikit-learn failed: {e}")
        return False
    
    try:
        import joblib
        print("✓ Joblib imported")
    except ImportError as e:
        print(f"✗ Joblib failed: {e}")
        return False
    
    try:
        from flask import Flask
        print("✓ Flask imported")
    except ImportError as e:
        print(f"✗ Flask failed: {e}")
        return False
    
    try:
        import scipy
        print("✓ SciPy imported")
    except ImportError as e:
        print(f"✗ SciPy failed: {e}")
        return False
    
    print("\nAll dependencies installed successfully!")
    return True


def test_config():
    print("\nTesting configuration...")
    
    try:
        from config import Config
        print(f"✓ Config loaded")
        print(f"  - Sampling rate: {Config.SAMPLING_RATE} Hz")
        print(f"  - Duration: {Config.DURATION}s")
        print(f"  - Genres: {len(Config.GENRES)}")
        return True
    except Exception as e:
        print(f"✗ Config failed: {e}")
        return False


def test_src():
    print("\nTesting source modules...")
    
    try:
        from src.feature_extractor import extract_features
        print("✓ Feature extractor loaded")
    except Exception as e:
        print(f"✗ Feature extractor failed: {e}")
        return False
    
    try:
        from src.dataset_generator import DatasetGenerator
        print("✓ Dataset generator loaded")
    except Exception as e:
        print(f"✗ Dataset generator failed: {e}")
        return False
    
    try:
        from src.model_trainer import AdvancedTrainer
        print("✓ Model trainer loaded")
    except Exception as e:
        print(f"✗ Model trainer failed: {e}")
        return False
    
    try:
        from src.classifier import MusicClassifier
        print("✓ Classifier loaded")
    except Exception as e:
        print(f"✗ Classifier failed: {e}")
        return False
    
    return True


def main():
    print("=" * 60)
    print("MUSIC GENRE CLASSIFICATION - INSTALLATION TEST")
    print("=" * 60)
    print()
    
    success = True
    
    success &= test_imports()
    success &= test_config()
    success &= test_src()
    
    print()
    print("=" * 60)
    
    if success:
        print("✓ ALL TESTS PASSED!")
        print("\nYour installation is working correctly.")
        print("You can now:")
        print("  1. Add training data and run: python train_model.py")
        print("  2. Start the web app with: python app.py")
        print("  3. Classify files with: python classify.py")
    else:
        print("✗ SOME TESTS FAILED!")
        print("\nPlease check the errors above and reinstall dependencies.")
        print("Run: pip install -r requirements.txt")
    
    print("=" * 60)


if __name__ == '__main__':
    main()
