import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, VotingClassifier
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
from pathlib import Path


class AdvancedTrainer:
    def __init__(self, dataset_path='dataset.csv'):
        self.dataset_path = Path(dataset_path)
        self.models = {}
        self.ensemble_model = None
        self.best_model = None
        self.label_encoder = None
        
    def load_data(self):
        df = pd.read_csv(self.dataset_path)
        feature_cols = [col for col in df.columns if col.startswith('feature_')]
        X = df[feature_cols].values
        y = df['label'].values
        return X, y
    
    def create_models(self):
        self.models = {
            'svm_rbf': SVC(kernel='rbf', C=100, gamma=0.1, probability=True),
            'svm_poly': SVC(kernel='poly', C=50, degree=3, probability=True),
            'random_forest': RandomForestClassifier(n_estimators=200, max_depth=15, min_samples_split=2),
            'gradient_boost': GradientBoostingClassifier(n_estimators=150, learning_rate=0.1, max_depth=5),
            'mlp': MLPClassifier(hidden_layer_sizes=(256, 128, 64), activation='relu', 
                               solver='adam', alpha=0.001, batch_size=32, learning_rate_init=0.01),
            'knn': KNeighborsClassifier(n_neighbors=5, weights='distance')
        }
        return self.models
    
    def train_individual_models(self, X_train, y_train, X_test, y_test):
        results = {}
        
        print("\nTraining individual models...")
        for name, model in self.models.items():
            print(f"Training {name}...")
            model.fit(X_train, y_train)
            
            y_pred = model.predict(X_test)
            accuracy = accuracy_score(y_test, y_pred)
            
            cv_scores = cross_val_score(model, X_train, y_train, cv=5)
            
            results[name] = {
                'model': model,
                'accuracy': accuracy,
                'cv_mean': cv_scores.mean(),
                'cv_std': cv_scores.std()
            }
            
            print(f"{name} - Accuracy: {accuracy:.4f}, CV: {cv_scores.mean():.4f}")
        
        return results
    
    def create_ensemble(self, X_train, y_train):
        estimators = [
            ('rf', self.models['random_forest']),
            ('gb', self.models['gradient_boost']),
            ('svm', self.models['svm_rbf'])
        ]
        
        self.ensemble_model = VotingClassifier(
            estimators=estimators,
            voting='soft',
            weights=[2, 2, 1]
        )
        
        self.ensemble_model.fit(X_train, y_train)
        return self.ensemble_model
    
    def evaluate(self, model, X_test, y_test):
        y_pred = model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        report = classification_report(y_test, y_pred, output_dict=True)
        conf_matrix = confusion_matrix(y_test, y_pred)
        
        return {
            'accuracy': accuracy,
            'report': report,
            'confusion_matrix': conf_matrix,
            'predictions': y_pred
        }
    
    def train(self):
        X, y = self.load_data()
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        self.create_models()
        results = self.train_individual_models(X_train, y_train, X_test, y_test)
        
        best_model_name = max(results, key=lambda x: results[x]['accuracy'])
        self.best_model = results[best_model_name]['model']
        
        print(f"\nBest individual model: {best_model_name}")
        
        self.create_ensemble(X_train, y_train)
        
        ensemble_eval = self.evaluate(self.ensemble_model, X_test, y_test)
        print(f"\nEnsemble Model Accuracy: {ensemble_eval['accuracy']:.4f}")
        
        best_eval = self.evaluate(self.best_model, X_test, y_test)
        print(f"Best Individual Model Accuracy: {best_eval['accuracy']:.4f}")
        
        if ensemble_eval['accuracy'] > best_eval['accuracy']:
            final_model = self.ensemble_model
            print("\nUsing Ensemble Model for predictions")
        else:
            final_model = self.best_model
            print("\nUsing Best Individual Model for predictions")
        
        joblib.dump(final_model, 'models/final_model.pkl')
        joblib.dump(self.best_model, 'models/best_individual_model.pkl')
        
        print("\nModels saved successfully!")
        
        return final_model, results, ensemble_eval


def main():
    trainer = AdvancedTrainer()
    final_model, results, ensemble_results = trainer.train()
    
    print("\n" + "="*50)
    print("TRAINING COMPLETE")
    print("="*50)
    print(f"Final Model Accuracy: {ensemble_results['accuracy']:.4f}")


if __name__ == '__main__':
    main()
