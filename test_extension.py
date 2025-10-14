#!/usr/bin/env python3
"""
Test script for the Python Auto Fix extension
This script tests the ML model and rule-based fixes
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'python'))

from model_trainer import PythonCodeFixer

def test_rule_based_fixes():
    """Test the rule-based fixes"""
    print("Testing rule-based fixes...")
    
    fixer = PythonCodeFixer()
    
    test_cases = [
        "print 'Hello World'",
        "print x",
        "if x > 5",
        "for i in range(10)",
        "while True",
        "def my_function()",
        "class MyClass()",
        "if x == None",
        "if y != None"
    ]
    
    for test_case in test_cases:
        fixed_code, confidence = fixer.rule_based_fix(test_case)
        print(f"Original: {test_case}")
        print(f"Fixed:    {fixed_code}")
        print(f"Confidence: {confidence:.2f}")
        print("-" * 50)

def test_ml_model():
    """Test the ML model"""
    print("\nTesting ML model...")
    
    fixer = PythonCodeFixer()
    
    # Train the model
    print("Training model...")
    fixer.train_model([], [], [])
    
    # Test predictions
    test_cases = [
        "print 'Hello World'",
        "if x > 5",
        "for i in range(10)",
        "def my_function()"
    ]
    
    for test_case in test_cases:
        fixed_code, confidence = fixer.predict_fix(test_case)
        print(f"Original: {test_case}")
        print(f"Fixed:    {fixed_code}")
        print(f"Confidence: {confidence:.2f}")
        print("-" * 50)

if __name__ == "__main__":
    test_rule_based_fixes()
    test_ml_model()
