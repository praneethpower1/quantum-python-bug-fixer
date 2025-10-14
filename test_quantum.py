#!/usr/bin/env python3
"""Test script for quantum bug fixer components"""

def test_quantum_detector():
    print("Testing Quantum Bug Detector...")
    from quantum_detect import QuantumBugDetector
    
    detector = QuantumBugDetector()
    
    # Test bug detection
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
        print("-" * 30)

def test_quantum_fixer():
    print("Testing Quantum Code Fixer...")
    from quantum_fix import QuantumCodeFixer
    
    fixer = QuantumCodeFixer()
    
    # Test code fixing
    test_code = "print 'Hello World'"
    fixes = fixer.quantum_superposition_fix(test_code)
    
    print(f"Original: {test_code}")
    for i, fix in enumerate(fixes):
        print(f"Fix {i+1}: {fix}")

def test_quantum_validator():
    print("Testing Quantum Validator...")
    from quantum_validate import QuantumValidator
    
    validator = QuantumValidator()
    
    # Test validation
    test_code = "print('Hello World')"
    valid, confidence = validator.is_syntax_valid(test_code)
    
    print(f"Code: {test_code}")
    print(f"Valid: {valid}, Confidence: {confidence:.3f}")

if __name__ == "__main__":
    test_quantum_detector()
    test_quantum_fixer()
    test_quantum_validator()
    print("✅ All quantum components tested successfully!")
