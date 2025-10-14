# Python Auto Fix - VS Code Extension

A VS Code extension that automatically detects Python code errors and suggests fixes using machine learning models trained on bug-fix pairs.

## Features

- **Real-time Error Detection**: Automatically detects common Python coding errors as you type
- **Quick Fix Suggestions**: Provides intelligent code fixes with confidence scores
- **ML-Powered**: Uses machine learning models trained on bug-fix pairs from Kaggle datasets
- **Configurable**: Customizable confidence thresholds and auto-apply options
- **Rule-based Fallback**: Falls back to rule-based fixes when ML model is not available

## Installation

1. Clone this repository
2. Install dependencies:
   ```bash
   npm install
   ```
3. Install Python dependencies:
   ```bash
   cd python
   pip install -r requirements.txt
   ```
4. Compile the extension:
   ```bash
   npm run compile
   ```
5. Press F5 to run the extension in a new Extension Development Host window

## Usage

### Basic Usage

1. Open a Python file in VS Code
2. The extension will automatically detect potential issues and show warnings
3. Click on the warning to see suggested fixes
4. Apply the fix using the Quick Fix action (Ctrl+.)

### Configuration

The extension can be configured through VS Code settings:

- `pythonAutoFix.enabled`: Enable/disable the extension (default: true)
- `pythonAutoFix.confidenceThreshold`: Minimum confidence for suggestions (default: 0.7)
- `pythonAutoFix.autoApplyFixes`: Automatically apply fixes without confirmation (default: false)

### Commands

- `Python Auto Fix: Enable` - Enable the extension
- `Python Auto Fix: Disable` - Disable the extension
- `Python Auto Fix: Retrain ML Model` - Retrain the ML model

## Supported Fixes

The extension can detect and fix common Python issues:

- Missing parentheses in print statements
- Missing colons in control structures (if, for, while, def, class)
- Incorrect None comparisons (== None → is None)
- Basic indentation issues
- And more...

## ML Model Training

### Using the Kaggle Dataset

1. Download the dataset from: https://www.kaggle.com/datasets/shamimhasan8/python-code-bug-and-fix-pairs/data
2. Place the dataset in the `data/` directory
3. Run the training script:
   ```bash
   cd python
   python model_trainer.py --train
   ```

### Training with Custom Data

You can train the model with your own bug-fix pairs by modifying the `generate_training_data()` method in `model_trainer.py`.

## Architecture

### Extension Components

- **Extension.ts**: Main extension entry point
- **DiagnosticProvider**: Detects code issues and creates diagnostics
- **CodeActionProvider**: Provides quick fix actions
- **MLModelManager**: Manages ML model loading and predictions
- **ConfigurationManager**: Handles extension configuration

### Python Components

- **model_trainer.py**: ML model training and prediction
- **requirements.txt**: Python dependencies

## Development

### Building the Extension

```bash
npm run compile
```

### Running Tests

```bash
npm test
```

### Linting

```bash
npm run lint
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

MIT License - see LICENSE file for details

## Acknowledgments

- Kaggle dataset: Python Code Bug & Fix Pairs
- VS Code Extension API
- scikit-learn for ML capabilities
