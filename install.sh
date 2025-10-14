#!/bin/bash

# Python Auto Fix Extension Installation Script

echo "Installing Python Auto Fix VS Code Extension..."

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "Error: Node.js is not installed. Please install Node.js first."
    exit 1
fi

# Check if npm is installed
if ! command -v npm &> /dev/null; then
    echo "Error: npm is not installed. Please install npm first."
    exit 1
fi

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

# Install Node.js dependencies
echo "Installing Node.js dependencies..."
npm install

# Install Python dependencies
echo "Installing Python dependencies..."
cd python
pip3 install -r requirements.txt
cd ..

# Compile the extension
echo "Compiling the extension..."
npm run compile

# Generate synthetic training data
echo "Generating synthetic training data..."
cd python
python3 dataset_processor.py --synthetic 1000 --output ../data/processed_data.json
cd ..

# Train the initial model
echo "Training the initial model..."
cd python
python3 model_trainer.py --train --model-path ../models
cd ..

echo "Installation completed successfully!"
echo ""
echo "To test the extension:"
echo "1. Press F5 in VS Code to run the extension in a new window"
echo "2. Open the test_sample.py file to see the extension in action"
echo ""
echo "To install the extension permanently:"
echo "1. Run: npm run package"
echo "2. Install the generated .vsix file in VS Code"
