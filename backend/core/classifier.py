import numpy as np
import librosa
import joblib
from pathlib import Path
from core.feature_extractor import extract_features
try:
    from config import Config
except ImportError:
    import sys
    import os
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    from config import Config


class MusicClassifier:
    def __init__(self, model_path='models/final_model.pkl'):
        self.model = joblib.load(model_path)
        self.genres = Config.GENRES
        
    def predict(self, audio_path):
        signal, sr = librosa.load(audio_path, sr=Config.SAMPLING_RATE, duration=30)
        features = extract_features(signal, sr)
        features = features.reshape(1, -1)
        
        prediction = self.model.predict(features)[0]
        
        if hasattr(self.model, 'predict_proba'):
            probabilities = self.model.predict_proba(features)[0]
            confidence = np.max(probabilities)
            
            sorted_indices = np.argsort(probabilities)[::-1]
            top_predictions = []
            for idx in sorted_indices[:3]:
                top_predictions.append({
                    'genre': self.genres[idx] if idx < len(self.genres) else f'Class_{idx}',
                    'confidence': float(probabilities[idx])
                })
        else:
            confidence = 1.0
            top_predictions = [{'genre': self.genres[prediction], 'confidence': 1.0}]
        
        return {
            'predicted_genre': self.genres[prediction] if prediction < len(self.genres) else f'Class_{prediction}',
            'confidence': float(confidence),
            'top_3_predictions': top_predictions
        }
    
    def predict_batch(self, audio_paths):
        results = []
        for path in audio_paths:
            try:
                result = self.predict(path)
                result['file'] = Path(path).name
                results.append(result)
            except Exception as e:
                results.append({
                    'file': Path(path).name,
                    'error': str(e)
                })
        return results
    
    def get_feature_importance(self, feature_names=None):
        if hasattr(self.model, 'feature_importances_'):
            importances = self.model.feature_importances_
            if feature_names:
                return dict(zip(feature_names, importances))
            return importances
        return None


def main():
    classifier = MusicClassifier()
    
    test_files = list(Path('test_audio').glob('*'))
    
    if test_files:
        results = classifier.predict_batch(test_files)
        for result in results:
            if 'error' not in result:
                print(f"\nFile: {result['file']}")
                print(f"Predicted Genre: {result['predicted_genre']}")
                print(f"Confidence: {result['confidence']:.2%}")
                print("Top 3 Predictions:")
                for pred in result['top_3_predictions']:
                    print(f"  - {pred['genre']}: {pred['confidence']:.2%}")
    else:
        print("No test files found. Please add audio files to 'test_audio' directory.")


if __name__ == '__main__':
    main()
