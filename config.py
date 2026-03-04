class Config:
    SAMPLING_RATE = 22050
    DURATION = 30
    
    GENRES = [
        'blues',
        'classical',
        'country',
        'disco',
        'hiphop',
        'jazz',
        'metal',
        'pop',
        'reggae',
        'rock'
    ]
    
    TRAIN_DIR = 'data/train'
    TEST_DIR = 'data/test'
    MODELS_DIR = 'models'
    UPLOAD_DIR = 'uploads'
    
    MAX_FILE_SIZE = 50 * 1024 * 1024
    ALLOWED_EXTENSIONS = {'wav', 'mp3', 'flac', 'ogg'}
    
    FEATURE_NAMES = [
        'spectral_centroid', 'spectral_bandwidth', 'spectral_rolloff',
        'spectral_flatness', 'spectral_contrast_1', 'spectral_contrast_2',
        'spectral_contrast_3', 'spectral_contrast_4', 'spectral_contrast_5',
        'spectral_contrast_6', 'spectral_contrast_7',
        'zero_crossing_rate', 'rms_energy', 'tempogram', 'onset_strength',
        'mfcc_mean_1', 'mfcc_mean_2', 'mfcc_mean_3', 'mfcc_mean_4', 'mfcc_mean_5',
        'mfcc_mean_6', 'mfcc_mean_7', 'mfcc_mean_8', 'mfcc_mean_9', 'mfcc_mean_10',
        'mfcc_mean_11', 'mfcc_mean_12', 'mfcc_mean_13', 'mfcc_mean_14', 'mfcc_mean_15',
        'mfcc_mean_16', 'mfcc_mean_17', 'mfcc_mean_18', 'mfcc_mean_19', 'mfcc_mean_20',
        'mfcc_std_1', 'mfcc_std_2', 'mfcc_std_3', 'mfcc_std_4', 'mfcc_std_5',
        'mfcc_std_6', 'mfcc_std_7', 'mfcc_std_8', 'mfcc_std_9', 'mfcc_std_10',
        'mfcc_std_11', 'mfcc_std_12', 'mfcc_std_13', 'mfcc_std_14', 'mfcc_std_15',
        'mfcc_std_16', 'mfcc_std_17', 'mfcc_std_18', 'mfcc_std_19', 'mfcc_std_20',
        'mfcc_var_1', 'mfcc_var_2', 'mfcc_var_3', 'mfcc_var_4', 'mfcc_var_5',
        'mfcc_var_6', 'mfcc_var_7', 'mfcc_var_8', 'mfcc_var_9', 'mfcc_var_10',
        'mfcc_var_11', 'mfcc_var_12', 'mfcc_var_13', 'mfcc_var_14', 'mfcc_var_15',
        'mfcc_var_16', 'mfcc_var_17', 'mfcc_var_18', 'mfcc_var_19', 'mfcc_var_20',
        'chroma_mean_1', 'chroma_mean_2', 'chroma_mean_3', 'chroma_mean_4',
        'chroma_mean_5', 'chroma_mean_6', 'chroma_mean_7', 'chroma_mean_8',
        'chroma_mean_9', 'chroma_mean_10', 'chroma_mean_11', 'chroma_mean_12',
        'chroma_std_1', 'chroma_std_2', 'chroma_std_3', 'chroma_std_4',
        'chroma_std_5', 'chroma_std_6', 'chroma_std_7', 'chroma_std_8',
        'chroma_std_9', 'chroma_std_10', 'chroma_std_11', 'chroma_std_12',
        'mel_mean_1', 'mel_mean_2', 'mel_mean_3', 'mel_mean_4', 'mel_mean_5',
        'mel_mean_6', 'mel_mean_7', 'mel_mean_8', 'mel_mean_9', 'mel_mean_10',
        'mel_std_1', 'mel_std_2', 'mel_std_3', 'mel_std_4', 'mel_std_5',
        'mel_std_6', 'mel_std_7', 'mel_std_8', 'mel_std_9', 'mel_std_10',
        'harmonic_rms', 'percussive_rms', 'tuning_estimate',
        'tempo', 'beat_interval_mean', 'beat_interval_std', 'rhythm_strength'
    ]
