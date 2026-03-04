import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.classifier import MusicClassifier


def main():
    print("=" * 60)
    print("MUSIC GENRE CLASSIFICATION - PREDICTION")
    print("=" * 60)
    
    classifier = MusicClassifier()
    
    test_dir = Path('test_audio')
    if not test_dir.exists():
        test_dir.mkdir(exist_ok=True)
        print("\nNo test files found.")
        print("Please add audio files to 'test_audio' directory and run again.")
        return
    
    test_files = list(test_dir.glob('*'))
    
    if not test_files:
        print("\nNo test files found.")
        print("Please add audio files to 'test_audio' directory and run again.")
        return
    
    print(f"\nFound {len(test_files)} file(s) to classify\n")
    
    results = classifier.predict_batch(test_files)
    
    for result in results:
        if 'error' not in result:
            print("-" * 60)
            print(f"File: {result['file']}")
            print(f"Predicted Genre: {result['predicted_genre']}")
            print(f"Confidence: {result['confidence']:.2%}")
            print("\nTop 3 Predictions:")
            for i, pred in enumerate(result['top_3_predictions'], 1):
                print(f"  {i}. {pred['genre']}: {pred['confidence']:.2%}")
            print()
        else:
            print(f"Error processing {result['file']}: {result['error']}")
    
    print("=" * 60)
    print("Classification complete!")


if __name__ == '__main__':
    main()
