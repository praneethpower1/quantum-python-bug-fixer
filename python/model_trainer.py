#!/usr/bin/env python3
"""
Python Auto Fix ML Model Trainer
This script trains a model to predict code fixes from buggy Python code.
"""

import os
import json
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import pickle
import re
from typing import List, Tuple, Dict
import argparse

class PythonCodeFixer:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            ngram_range=(1, 3),
            stop_words=None,
            lowercase=False
        )
        self.model = RandomForestRegressor(
            n_estimators=100,
            random_state=42,
            max_depth=10
        )
        self.is_trained = False
        
        # Common Python bug patterns and their fixes
        self.bug_patterns = {
            'print_parentheses': {
                'pattern': r'print\s+([^()]+)(?!\s*\()',
                'fix': lambda m: f'print({m.group(1)})',
                'description': 'Missing parentheses in print statement'
            },
            'missing_colon_if': {
                'pattern': r'if\s+([^:]+)(?!\s*:)',
                'fix': lambda m: f'if {m.group(1)}:',
                'description': 'Missing colon in if statement'
            },
            'missing_colon_for': {
                'pattern': r'for\s+([^:]+)(?!\s*:)',
                'fix': lambda m: f'for {m.group(1)}:',
                'description': 'Missing colon in for loop'
            },
            'missing_colon_while': {
                'pattern': r'while\s+([^:]+)(?!\s*:)',
                'fix': lambda m: f'while {m.group(1)}:',
                'description': 'Missing colon in while loop'
            },
            'missing_colon_def': {
                'pattern': r'def\s+([^:]+)(?!\s*:)',
                'fix': lambda m: f'def {m.group(1)}:',
                'description': 'Missing colon in function definition'
            },
            'missing_colon_class': {
                'pattern': r'class\s+([^:]+)(?!\s*:)',
                'fix': lambda m: f'class {m.group(1)}:',
                'description': 'Missing colon in class definition'
            },
            'none_comparison': {
                'pattern': r'==\s*None',
                'fix': lambda m: 'is None',
                'description': 'Use "is None" instead of "== None"'
            },
            'not_none_comparison': {
                'pattern': r'!=\s*None',
                'fix': lambda m: 'is not None',
                'description': 'Use "is not None" instead of "!= None"'
            },
            'indentation_error': {
                'pattern': r'^(\s*)([^\s].*)',
                'fix': lambda m: m.group(0),  # Keep as is, just detect
                'description': 'Potential indentation issue'
            }
        }

    def preprocess_code(self, code: str) -> str:
        """Preprocess code for analysis"""
        # Remove comments
        code = re.sub(r'#.*$', '', code, flags=re.MULTILINE)
        # Remove docstrings
        code = re.sub(r'""".*?"""', '', code, flags=re.DOTALL)
        code = re.sub(r"'''.*?'''", '', code, flags=re.DOTALL)
        # Normalize whitespace
        code = re.sub(r'\s+', ' ', code)
        return code.strip()

    def extract_features(self, code: str) -> Dict[str, any]:
        """Extract features from code"""
        features = {}
        
        # Basic features
        features['length'] = len(code)
        features['lines'] = code.count('\n') + 1
        features['indentation_level'] = len(code) - len(code.lstrip())
        
        # Pattern-based features
        for pattern_name, pattern_info in self.bug_patterns.items():
            matches = re.findall(pattern_info['pattern'], code)
            features[f'has_{pattern_name}'] = len(matches) > 0
            features[f'{pattern_name}_count'] = len(matches)
        
        # Syntax features
        features['has_print'] = 'print' in code
        features['has_if'] = 'if ' in code
        features['has_for'] = 'for ' in code
        features['has_while'] = 'while ' in code
        features['has_def'] = 'def ' in code
        features['has_class'] = 'class ' in code
        features['has_import'] = 'import' in code
        features['has_from'] = 'from ' in code
        
        return features

    def generate_training_data(self) -> Tuple[List[str], List[str], List[float]]:
        """Generate synthetic training data based on common patterns"""
        buggy_codes = []
        fixed_codes = []
        confidences = []
        
        # Generate examples for each pattern
        examples = [
            ("print 'Hello World'", "print('Hello World')", 0.9),
            ("print x", "print(x)", 0.9),
            ("if x > 5", "if x > 5:", 0.8),
            ("for i in range(10)", "for i in range(10):", 0.8),
            ("while True", "while True:", 0.8),
            ("def my_function()", "def my_function():", 0.9),
            ("class MyClass()", "class MyClass():", 0.9),
            ("if x == None", "if x is None", 0.7),
            ("if x != None", "if x is not None", 0.7),
            ("print 'test'", "print('test')", 0.9),
            ("for item in list", "for item in list:", 0.8),
            ("while condition", "while condition:", 0.8),
        ]
        
        for buggy, fixed, confidence in examples:
            buggy_codes.append(buggy)
            fixed_codes.append(fixed)
            confidences.append(confidence)
        
        return buggy_codes, fixed_codes, confidences

    def train_model(self, buggy_codes: List[str], fixed_codes: List[str], confidences: List[float]):
        """Train the model"""
        print("Training model...")
        
        # Generate training data if not provided
        if not buggy_codes:
            buggy_codes, fixed_codes, confidences = self.generate_training_data()
        
        # Extract features
        X = []
        y = []
        
        for buggy, fixed, confidence in zip(buggy_codes, fixed_codes, confidences):
            features = self.extract_features(buggy)
            X.append(list(features.values()))
            y.append(confidence)
        
        # Convert to numpy arrays
        X = np.array(X)
        y = np.array(y)
        
        # Train the model
        self.model.fit(X, y)
        self.is_trained = True
        
        print("Model trained successfully!")

    def predict_fix(self, code: str) -> Tuple[str, float]:
        """Predict a fix for the given code"""
        if not self.is_trained:
            # Use rule-based approach if model is not trained
            return self.rule_based_fix(code)
        
        # Extract features
        features = self.extract_features(code)
        X = np.array([list(features.values())])
        
        # Predict confidence
        confidence = self.model.predict(X)[0]
        
        # Apply rule-based fix
        fixed_code, _ = self.rule_based_fix(code)
        
        return fixed_code, confidence

    def rule_based_fix(self, code: str) -> Tuple[str, float]:
        """Apply rule-based fixes"""
        fixed_code = code
        confidence = 0.0
        
        for pattern_name, pattern_info in self.bug_patterns.items():
            if re.search(pattern_info['pattern'], code):
                fixed_code = re.sub(pattern_info['pattern'], pattern_info['fix'], code)
                confidence = 0.8  # Default confidence for rule-based fixes
                break
        
        return fixed_code, confidence

    def save_model(self, model_path: str):
        """Save the trained model"""
        if not self.is_trained:
            raise ValueError("Model is not trained yet")
        
        os.makedirs(model_path, exist_ok=True)
        
        # Save the model
        with open(os.path.join(model_path, 'model.pkl'), 'wb') as f:
            pickle.dump(self.model, f)
        
        # Save the vectorizer
        with open(os.path.join(model_path, 'vectorizer.pkl'), 'wb') as f:
            pickle.dump(self.vectorizer, f)
        
        # Save metadata (without lambda functions)
        metadata = {
            'is_trained': self.is_trained,
            'bug_patterns': {name: {'pattern': info['pattern'], 'description': info['description']} 
                           for name, info in self.bug_patterns.items()}
        }
        
        with open(os.path.join(model_path, 'metadata.json'), 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print(f"Model saved to {model_path}")

    def load_model(self, model_path: str):
        """Load a trained model"""
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model path {model_path} does not exist")
        
        # Load the model
        with open(os.path.join(model_path, 'model.pkl'), 'rb') as f:
            self.model = pickle.load(f)
        
        # Load the vectorizer
        with open(os.path.join(model_path, 'vectorizer.pkl'), 'rb') as f:
            self.vectorizer = pickle.load(f)
        
        # Load metadata
        with open(os.path.join(model_path, 'metadata.json'), 'r') as f:
            metadata = json.load(f)
        
        self.is_trained = metadata['is_trained']
        # Reconstruct bug_patterns with fix functions
        self.bug_patterns = {}
        for name, info in metadata['bug_patterns'].items():
            self.bug_patterns[name] = {
                'pattern': info['pattern'],
                'description': info['description'],
                'fix': lambda m: m.group(0)  # Default fix function
            }
        
        print(f"Model loaded from {model_path}")

def main():
    parser = argparse.ArgumentParser(description='Train Python code fixer model')
    parser.add_argument('--train', action='store_true', help='Train the model')
    parser.add_argument('--predict', type=str, help='Predict fix for given code')
    parser.add_argument('--model-path', type=str, default='./models', help='Path to save/load model')
    
    args = parser.parse_args()
    
    fixer = PythonCodeFixer()
    
    if args.train:
        # Train the model
        fixer.train_model([], [], [])
        fixer.save_model(args.model_path)
    
    elif args.predict:
        # Load model and predict
        try:
            fixer.load_model(args.model_path)
        except FileNotFoundError:
            print("Model not found, using rule-based approach")
        
        fixed_code, confidence = fixer.predict_fix(args.predict)
        print(f"Original: {args.predict}")
        print(f"Fixed: {fixed_code}")
        print(f"Confidence: {confidence:.2f}")
    
    else:
        print("Please specify --train or --predict")

if __name__ == "__main__":
    main()
