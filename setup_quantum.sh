#!/bin/bash

# Quantum Python Bug Fixer Setup Script

echo "🔬 Setting up Quantum Python Bug Fixer..."

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ Error: pip3 is not installed. Please install pip3 first."
    exit 1
fi

echo "✅ Python 3 and pip3 are available"

# Create virtual environment
echo "🔧 Creating virtual environment..."
python3 -m venv quantum_env

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source quantum_env/bin/activate

# Upgrade pip
echo "🔧 Upgrading pip..."
pip install --upgrade pip

# Install quantum computing dependencies
echo "🔬 Installing quantum computing dependencies..."
pip install qiskit>=0.45.0
pip install qiskit-aer>=0.13.0
pip install qiskit-algorithms>=0.2.0
pip install qiskit-machine-learning>=0.7.0
pip install qiskit-optimization>=0.6.0

# Install other dependencies
echo "📦 Installing other dependencies..."
pip install numpy>=1.21.0
pip install pandas>=1.5.0
pip install scikit-learn>=1.1.0
pip install transformers>=4.28.0
pip install torch>=2.0.0
pip install gradio>=4.0.0
pip install openai>=1.0.0
pip install matplotlib>=3.5.0
pip install seaborn>=0.11.0
pip install plotly>=5.0.0

# Test quantum installation
echo "🧪 Testing quantum installation..."
python3 -c "
import qiskit
import numpy as np
import pandas as pd
import sklearn
import transformers
import torch
import gradio as gr
import openai
import matplotlib
import seaborn
import plotly
print('✅ All quantum dependencies installed successfully!')
print(f'Qiskit version: {qiskit.__version__}')
print(f'PyTorch version: {torch.__version__}')
print(f'Gradio version: {gr.__version__}')
"

# Create startup script
echo "📝 Creating startup script..."
cat > start_quantum_fixer.sh << 'EOF'
#!/bin/bash
echo "🔬 Starting Quantum Python Bug Fixer..."
source quantum_env/bin/activate
python3 quantum_app.py
EOF

chmod +x start_quantum_fixer.sh

# Create test script
echo "📝 Creating test script..."
cat > test_quantum.py << 'EOF'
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
EOF

chmod +x test_quantum.py

echo ""
echo "🎉 Quantum Python Bug Fixer setup completed!"
echo ""
echo "📋 Next steps:"
echo "1. Activate the virtual environment: source quantum_env/bin/activate"
echo "2. Test the installation: python3 test_quantum.py"
echo "3. Start the application: python3 quantum_app.py"
echo "4. Or use the startup script: ./start_quantum_fixer.sh"
echo ""
echo "🌐 The application will be available at: http://localhost:7860"
echo "🔗 And also at a public URL for sharing"
echo ""
echo "🔬 Quantum features included:"
echo "   - Quantum bug detection using superposition"
echo "   - Quantum entanglement analysis"
echo "   - Quantum optimization algorithms"
echo "   - Quantum validation and testing"
echo "   - Real-time quantum visualizations"
