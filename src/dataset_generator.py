import os
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.preprocessing import StandardScaler, LabelEncoder
from src.feature_extractor import extract_features, extract_deep_features
from config import Config


class DatasetGenerator:
    def __init__(self, train_dir=Config.TRAIN_DIR):
        self.train_dir = Path(train_dir)
        self.genres = Config.GENRES
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        
    def load_audio_files(self, genre_path):
        audio_files = list(genre_path.glob('*.wav')) + \
                     list(genre_path.glob('*.mp3')) + \
                     list(genre_path.glob('*.flac')) + \
                     list(genre_path.glob('*.ogg'))
        return audio_files
    
    def augment_audio(self, signal, sr):
        augmented_signals = [signal]
        
        pitch_shifted = librosa.effects.pitch_shift(signal, sr=sr, n_steps=np.random.uniform(-2, 2))
        augmented_signals.append(pitch_shifted)
        
        time_stretched = librosa.effects.time_stretch(signal, rate=np.random.uniform(0.8, 1.2))
        if len(time_stretched) >= sr:
            augmented_signals.append(time_stretched[:sr])
        
        noise = np.random.normal(0, 0.01, len(signal))
        noisy_signal = signal + noise
        augmented_signals.append(noisy_signal)
        
        return augmented_signals
    
    def extract_genre_features(self, genre_path, genre_name):
        features_list = []
        deep_features_list = []
        
        audio_files = self.load_audio_files(genre_path)
        
        for audio_file in audio_files[:50]:
            try:
                signal, sr = librosa.load(audio_file, sr=Config.SAMPLING_RATE, duration=30)
                
                features = extract_features(signal, sr)
                features_list.append(features)
                
                deep_features = extract_deep_features(signal, sr)
                deep_features_list.append(deep_features)
                
                augmented_signals = self.augment_audio(signal, sr)
                for aug_signal in augmented_signals[1:2]:
                    aug_features = extract_features(aug_signal, sr)
                    features_list.append(aug_features)
                    
            except Exception as e:
                print(f"Error processing {audio_file}: {e}")
                continue
        
        return features_list, deep_features_list
    
    def generate_dataset(self, output_path='dataset.csv'):
        all_features = []
        all_labels = []
        all_deep_features = []
        
        print("Extracting features from training data...")
        
        for genre in self.genres:
            genre_path = self.train_dir / genre
            if not genre_path.exists():
                print(f"Genre directory not found: {genre_path}")
                continue
                
            features, deep_features = self.extract_genre_features(genre_path, genre)
            
            for feature in features:
                all_features.append(feature)
                all_labels.append(genre)
            
            all_deep_features.extend(deep_features)
        
        X = np.array(all_features)
        y = np.array(all_labels)
        
        X_scaled = self.scaler.fit_transform(X)
        y_encoded = self.label_encoder.fit_transform(y)
        
        feature_columns = [f'feature_{i}' for i in range(X_scaled.shape[1])]
        df = pd.DataFrame(X_scaled, columns=feature_columns)
        df['label'] = y_encoded
        df['genre'] = y
        
        df.to_csv(output_path, index=False)
        print(f"Dataset saved to {output_path}")
        print(f"Total samples: {len(df)}")
        print(f"Number of features: {X_scaled.shape[1]}")
        
        np.save('deep_features.npy', all_deep_features)
        
        return df, all_deep_features
    
    def get_label_encoder(self):
        return self.label_encoder
    
    def get_scaler(self):
        return self.scaler


def main():
    generator = DatasetGenerator()
    dataset, deep_features = generator.generate_dataset()
    print("\nDataset generation complete!")
    print(f"Classes: {generator.label_encoder.classes_}")


if __name__ == '__main__':
    main()
