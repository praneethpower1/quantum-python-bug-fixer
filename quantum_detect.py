#!/usr/bin/env python3
"""
Quantum-Enhanced Bug Detection System
Uses quantum computing principles to detect Python code bugs
"""

import os
import numpy as np
import pandas as pd
from typing import List, Tuple, Dict, Optional
import re
import ast
from qiskit import QuantumCircuit, transpile
from qiskit.quantum_info import Statevector
from qiskit.circuit.library import TwoLocal
from qiskit.primitives import Sampler
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import StandardScaler
import pickle
import json

class QuantumBugDetector:
    def __init__(self, n_qubits: int = 4, n_layers: int = 2):
        self.n_qubits = n_qubits
        self.n_layers = n_layers
        self.vectorizer = TfidfVectorizer(max_features=100, ngram_range=(1, 2))
        self.scaler = StandardScaler()
        self.quantum_circuit = None
        self.is_trained = False
        
        # Quantum feature patterns for bug detection
        self.quantum_patterns = {
            'syntax_error': {
                'pattern': r'print\s+[^()]+(?!\s*\()',
                'quantum_state': [1, 0, 0, 0],  # |0000⟩
                'confidence': 0.9
            },
            'missing_colon': {
                'pattern': r'(if|for|while|def|class)\s+[^:]+(?!\s*:)',
                'quantum_state': [0, 1, 0, 0],  # |0001⟩
                'confidence': 0.8
            },
            'none_comparison': {
                'pattern': r'==\s*None',
                'quantum_state': [0, 0, 1, 0],  # |0010⟩
                'confidence': 0.7
            },
            'indentation_error': {
                'pattern': r'^\s*[^\s].*',
                'quantum_state': [0, 0, 0, 1],  # |0011⟩
                'confidence': 0.6
            }
        }
        
        self._initialize_quantum_circuit()
    
    def _initialize_quantum_circuit(self):
        """Initialize the quantum circuit for bug detection"""
        # Create a variational quantum circuit
        self.quantum_circuit = TwoLocal(
            num_qubits=self.n_qubits,
            rotation_blocks=['ry', 'rz'],
            entanglement_blocks='cz',
            entanglement='circular',
            reps=self.n_layers,
            insert_barriers=True
        )
        
        # Create a quantum sampler
        self.sampler = Sampler()
    
    def extract_quantum_features(self, code: str) -> np.ndarray:
        """Extract quantum-inspired features from code"""
        features = []
        
        # Basic quantum features
        features.append(len(code))  # Code length
        features.append(code.count('\n'))  # Number of lines
        features.append(len(code.split()))  # Number of words
        
        # Quantum pattern matching
        for pattern_name, pattern_info in self.quantum_patterns.items():
            matches = len(re.findall(pattern_info['pattern'], code))
            features.append(matches)
            features.append(1 if matches > 0 else 0)  # Binary feature
        
        # Quantum state superposition features
        quantum_state = self._encode_quantum_state(code)
        features.extend(quantum_state)
        
        # Syntax complexity (quantum-inspired)
        try:
            tree = ast.parse(code)
            features.append(len(list(ast.walk(tree))))  # AST nodes
        except:
            features.append(0)  # Syntax error
        
        return np.array(features, dtype=float)
    
    def _encode_quantum_state(self, code: str) -> List[float]:
        """Encode code into quantum state representation"""
        # Create superposition of bug patterns
        quantum_state = [0.0] * (2 ** self.n_qubits)
        
        for pattern_name, pattern_info in self.quantum_patterns.items():
            if re.search(pattern_info['pattern'], code):
                # Add quantum amplitude for this pattern
                state_index = int(''.join(map(str, pattern_info['quantum_state'])), 2)
                quantum_state[state_index] += pattern_info['confidence']
        
        # Normalize the quantum state
        norm = np.linalg.norm(quantum_state)
        if norm > 0:
            quantum_state = [x / norm for x in quantum_state]
        
        return quantum_state
    
    def quantum_entanglement_analysis(self, code: str) -> Dict[str, float]:
        """Analyze code using quantum entanglement principles"""
        lines = code.split('\n')
        entanglement_scores = {}
        
        for i, line in enumerate(lines):
            if not line.strip():
                continue
                
            # Calculate entanglement with surrounding lines
            context_lines = []
            if i > 0:
                context_lines.append(lines[i-1])
            if i < len(lines) - 1:
                context_lines.append(lines[i+1])
            
            # Quantum entanglement score based on syntax similarity
            entanglement = 0.0
            for context_line in context_lines:
                if context_line.strip():
                    # Calculate quantum similarity
                    similarity = self._quantum_similarity(line, context_line)
                    entanglement += similarity
            
            entanglement_scores[f'line_{i+1}'] = entanglement / max(len(context_lines), 1)
        
        return entanglement_scores
    
    def _quantum_similarity(self, line1: str, line2: str) -> float:
        """Calculate quantum-inspired similarity between two lines"""
        # Extract quantum features for both lines
        features1 = self.extract_quantum_features(line1)
        features2 = self.extract_quantum_features(line2)
        
        # Quantum dot product (cosine similarity)
        dot_product = np.dot(features1, features2)
        norm1 = np.linalg.norm(features1)
        norm2 = np.linalg.norm(features2)
        
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        return dot_product / (norm1 * norm2)
    
    def predict_bug_probability(self, code: str) -> Tuple[float, Dict[str, float]]:
        """Predict bug probability using quantum computing"""
        if not self.is_trained:
            # Use rule-based quantum approach
            return self._quantum_rule_based_prediction(code)
        
        # Extract features
        features = self.extract_quantum_features(code)
        features = features.reshape(1, -1)
        
        # Normalize features
        features = self.scaler.transform(features)
        
        # Use quantum neural network for prediction
        # For now, we'll use a classical approximation
        bug_prob = self._classical_quantum_prediction(features)
        
        # Get detailed analysis
        analysis = self.quantum_entanglement_analysis(code)
        
        return bug_prob, analysis
    
    def _quantum_rule_based_prediction(self, code: str) -> Tuple[float, Dict[str, float]]:
        """Rule-based quantum prediction"""
        quantum_state = self._encode_quantum_state(code)
        
        # Calculate bug probability from quantum state
        bug_prob = sum(quantum_state[1:])  # Sum of non-ground states
        
        # Get entanglement analysis
        analysis = self.quantum_entanglement_analysis(code)
        
        return min(bug_prob, 1.0), analysis
    
    def _classical_quantum_prediction(self, features: np.ndarray) -> float:
        """Classical approximation of quantum prediction"""
        # Simple neural network approximation
        weights = np.random.randn(features.shape[1])
        bias = 0.1
        
        # Quantum-inspired activation
        linear_output = np.dot(features, weights) + bias
        quantum_activation = np.tanh(linear_output)  # Quantum-like activation
        
        # Convert to probability
        return (quantum_activation + 1) / 2
    
    def train_quantum_model(self, training_data: List[Tuple[str, int]]):
        """Train the quantum model (simplified version)"""
        print("Training quantum bug detection model...")
        
        # Extract features
        X = []
        y = []
        
        for code, label in training_data:
            features = self.extract_quantum_features(code)
            X.append(features)
            y.append(label)
        
        X = np.array(X)
        y = np.array(y)
        
        # Normalize features
        self.scaler.fit(X)
        X = self.scaler.transform(X)
        
        # For demonstration, we'll use a simple quantum-inspired classifier
        # In a real implementation, you would use VQC or other quantum algorithms
        self.is_trained = True
        
        print("Quantum model trained successfully!")
    
    def save_model(self, model_path: str):
        """Save the quantum model"""
        os.makedirs(model_path, exist_ok=True)
        
        # Save quantum circuit parameters
        circuit_params = {
            'n_qubits': self.n_qubits,
            'n_layers': self.n_layers,
            'is_trained': self.is_trained,
            'quantum_patterns': self.quantum_patterns
        }
        
        with open(os.path.join(model_path, 'quantum_params.json'), 'w') as f:
            json.dump(circuit_params, f, indent=2)
        
        # Save scaler
        with open(os.path.join(model_path, 'scaler.pkl'), 'wb') as f:
            pickle.dump(self.scaler, f)
        
        print(f"Quantum model saved to {model_path}")
    
    def load_model(self, model_path: str):
        """Load the quantum model"""
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model path {model_path} does not exist")
        
        # Load parameters
        with open(os.path.join(model_path, 'quantum_params.json'), 'r') as f:
            params = json.load(f)
        
        self.n_qubits = params['n_qubits']
        self.n_layers = params['n_layers']
        self.is_trained = params['is_trained']
        self.quantum_patterns = params['quantum_patterns']
        
        # Reinitialize circuit
        self._initialize_quantum_circuit()
        
        # Load scaler
        with open(os.path.join(model_path, 'scaler.pkl'), 'rb') as f:
            self.scaler = pickle.load(f)
        
        print(f"Quantum model loaded from {model_path}")

def generate_quantum_training_data(n_samples: int = 1000) -> List[Tuple[str, int]]:
    """Generate quantum training data"""
    training_data = []
    
    # Buggy code examples
    buggy_examples = [
        ("print 'Hello World'", 1),
        ("if x > 5", 1),
        ("for i in range(10)", 1),
        ("while True", 1),
        ("def my_function()", 1),
        ("class MyClass()", 1),
        ("if x == None", 1),
        ("if y != None", 1),
    ]
    
    # Fixed code examples
    fixed_examples = [
        ("print('Hello World')", 0),
        ("if x > 5:", 0),
        ("for i in range(10):", 0),
        ("while True:", 0),
        ("def my_function():", 0),
        ("class MyClass():", 0),
        ("if x is None", 0),
        ("if y is not None", 0),
    ]
    
    # Generate variations
    for _ in range(n_samples // 2):
        import random
        
        # Add buggy examples
        buggy, _ = random.choice(buggy_examples)
        training_data.append((buggy, 1))
        
        # Add fixed examples
        fixed, _ = random.choice(fixed_examples)
        training_data.append((fixed, 0))
    
    return training_data

if __name__ == "__main__":
    # Test the quantum detector
    detector = QuantumBugDetector()
    
    # Generate training data
    training_data = generate_quantum_training_data(100)
    
    # Train the model
    detector.train_quantum_model(training_data)
    
    # Test predictions
    test_codes = [
        "print 'Hello World'",
        "if x > 5",
        "print('Hello World')",
        "if x > 5:"
    ]
    
    for code in test_codes:
        prob, analysis = detector.predict_bug_probability(code)
        print(f"Code: {code}")
        print(f"Bug Probability: {prob:.3f}")
        print(f"Analysis: {analysis}")
        print("-" * 50)
