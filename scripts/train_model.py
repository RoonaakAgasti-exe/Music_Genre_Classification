import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.dataset_generator import DatasetGenerator
from src.model_trainer import AdvancedTrainer


def main():
    print("=" * 60)
    print("MUSIC GENRE CLASSIFICATION - TRAINING PIPELINE")
    print("=" * 60)
    
    print("\nStep 1: Generating Dataset...")
    generator = DatasetGenerator()
    dataset, deep_features = generator.generate_dataset()
    
    print("\n" + "=" * 60)
    print("\nStep 2: Training Models...")
    trainer = AdvancedTrainer()
    final_model, results, ensemble_results = trainer.train()
    
    print("\n" + "=" * 60)
    print("TRAINING COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    print(f"\nFinal Model Accuracy: {ensemble_results['accuracy']:.2%}")
    print("\nModels saved in 'models/' directory:")
    print("  - final_model.pkl (Best performing model)")
    print("  - best_individual_model.pkl (Best single model)")
    print("\nYou can now run the web application with: python app.py")


if __name__ == '__main__':
    main()
