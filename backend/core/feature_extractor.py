import librosa
import numpy as np
from scipy import stats
from config import Config


def extract_spectral_features(signal, sr):
    spectral_centroid = np.mean(librosa.feature.spectral_centroid(y=signal, sr=sr)[0])
    spectral_bandwidth = np.mean(librosa.feature.spectral_bandwidth(y=signal, sr=sr)[0])
    spectral_rolloff = np.mean(librosa.feature.spectral_rolloff(y=signal, sr=sr)[0])
    spectral_contrast = np.mean(librosa.feature.spectral_contrast(y=signal, sr=sr), axis=1)
    spectral_flatness = np.mean(librosa.feature.spectral_flatness(y=signal)[0])
    
    return [spectral_centroid, spectral_bandwidth, spectral_rolloff, spectral_flatness] + list(spectral_contrast)


def extract_temporal_features(signal):
    zero_crossing_rate = np.mean(librosa.feature.zero_crossing_rate(signal)[0])
    rms_energy = np.mean(librosa.feature.rms(y=signal)[0])
    tempogram = np.mean(librosa.feature.tempogram(y=signal, sr=Config.SAMPLING_RATE))
    onset_strength = np.mean(librosa.onset.onset_strength(y=signal, sr=Config.SAMPLING_RATE))
    
    return [zero_crossing_rate, rms_energy, tempogram, onset_strength]


def extract_mfcc_features(signal, sr):
    mfccs = librosa.feature.mfcc(y=signal, sr=sr, n_mfcc=20)
    mfcc_means = [np.mean(mfcc) for mfcc in mfccs]
    mfcc_stds = [np.std(mfcc) for mfcc in mfccs]
    mfcc_vars = [np.var(mfcc) for mfcc in mfccs]
    
    return mfcc_means + mfcc_stds + mfcc_vars


def extract_chroma_features(signal, sr):
    chroma = librosa.feature.chroma_stft(y=signal, sr=sr)
    chroma_means = [np.mean(c) for c in chroma]
    chroma_stds = [np.std(c) for c in chroma]
    
    return chroma_means + chroma_stds


def extract_mel_features(signal, sr):
    mel_spec = librosa.feature.melspectrogram(y=signal, sr=sr, n_mels=64)
    mel_db = librosa.power_to_db(mel_spec)
    mel_means = [np.mean(mel) for mel in mel_db]
    mel_stds = [np.std(mel) for mel in mel_db]
    
    return mel_means + mel_stds


def extract_harmonic_features(signal, sr):
    harmonic, percussive = librosa.effects.hpss(signal)
    harmonic_rms = np.mean(librosa.feature.rms(y=harmonic)[0])
    percussive_rms = np.mean(librosa.feature.rms(y=percussive)[0])
    tuning_estimate = librosa.estimate_tuning(y=signal, sr=sr)
    
    return [harmonic_rms, percussive_rms, tuning_estimate]


def extract_rhythm_features(signal, sr):
    tempo, beats = librosa.beat.beat_track(y=signal, sr=sr)
    beat_intervals = np.diff(beats) if len(beats) > 1 else [0]
    rhythm_strength = np.mean(librosa.onset.onset_strength(y=signal, sr=sr))
    
    return [tempo if isinstance(tempo, (int, float)) else tempo[0], 
            np.mean(beat_intervals), np.std(beat_intervals), rhythm_strength]


def extract_features(signal, sr=Config.SAMPLING_RATE):
    features = []
    features.extend(extract_spectral_features(signal, sr))
    features.extend(extract_temporal_features(signal))
    features.extend(extract_mfcc_features(signal, sr))
    features.extend(extract_chroma_features(signal, sr))
    features.extend(extract_mel_features(signal, sr))
    features.extend(extract_harmonic_features(signal, sr))
    features.extend(extract_rhythm_features(signal, sr))
    
    return np.array(features)


def extract_deep_features(signal, sr):
    mel_spec = librosa.feature.melspectrogram(y=signal, sr=sr, n_mels=128)
    mel_db = librosa.power_to_db(mel_spec, ref=np.max)
    
    # Normalize to 0-1
    mel_db = (mel_db - mel_db.min()) / (mel_db.max() - mel_db.min() + 1e-6)
    
    delta = librosa.feature.delta(mel_db)
    delta2 = librosa.feature.delta(mel_db, order=2)
    
    return {
        'mel_spectrogram': mel_db,
        'delta': delta,
        'delta2': delta2
    }


def get_spectrogram_image(audio_path, duration=10, n_mels=128):
    """Generates a Mel Spectrogram image (numpy array) for CNN input."""
    signal, sr = librosa.load(audio_path, sr=Config.SAMPLING_RATE, duration=duration)
    
    # Standardize length
    target_length = sr * duration
    if len(signal) < target_length:
        signal = np.pad(signal, (0, target_length - len(signal)))
    else:
        signal = signal[:target_length]
        
    mel_spec = librosa.feature.melspectrogram(y=signal, sr=sr, n_mels=n_mels)
    mel_db = librosa.power_to_db(mel_spec, ref=np.max)
    
    # Normalize to 0-255 for image-like representation
    mel_db = (mel_db - mel_db.min()) / (mel_db.max() - mel_db.min() + 1e-6)
    mel_db = (mel_db * 255).astype(np.uint8)
    
    return mel_db
