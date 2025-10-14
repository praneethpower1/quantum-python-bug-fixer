#!/usr/bin/env python3
"""
Dataset Processor for Python Auto Fix Extension
Downloads and processes the Kaggle dataset for training the ML model.
"""

import os
import pandas as pd
import requests
import zipfile
import json
from typing import List, Tuple, Dict
import argparse

class DatasetProcessor:
    def __init__(self, data_dir: str = "./data"):
        self.data_dir = data_dir
        self.ensure_data_directory()
    
    def ensure_data_directory(self):
        """Create data directory if it doesn't exist"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def download_kaggle_dataset(self, kaggle_username: str, kaggle_key: str):
        """
        Download the Kaggle dataset
        Note: This requires Kaggle API credentials
        """
        try:
            import kaggle
            from kaggle.api.kaggle_api_extended import KaggleApi
            
            api = KaggleApi()
            api.authenticate()
            
            # Download the dataset
            api.dataset_download_files(
                'shamimhasan8/python-code-bug-and-fix-pairs',
                path=self.data_dir,
                unzip=True
            )
            
            print("Dataset downloaded successfully!")
            
        except ImportError:
            print("Kaggle API not installed. Please install it with: pip install kaggle")
            print("Or manually download the dataset from:")
            print("https://www.kaggle.com/datasets/shamimhasan8/python-code-bug-and-fix-pairs/data")
        except Exception as e:
            print(f"Error downloading dataset: {e}")
            print("Please manually download the dataset and place it in the data/ directory")
    
    def process_dataset(self, csv_file: str) -> Tuple[List[str], List[str], List[float]]:
        """
        Process the dataset CSV file and extract bug-fix pairs
        """
        if not os.path.exists(csv_file):
            raise FileNotFoundError(f"Dataset file {csv_file} not found")
        
        print(f"Processing dataset: {csv_file}")
        
        # Read the CSV file
        df = pd.read_csv(csv_file)
        
        buggy_codes = []
        fixed_codes = []
        confidences = []
        
        # Process each row
        for index, row in df.iterrows():
            try:
                # Assuming the CSV has columns like 'buggy_code' and 'fixed_code'
                # Adjust column names based on actual dataset structure
                buggy_code = str(row.get('buggy_code', row.get('bug', row.get('code', ''))))
                fixed_code = str(row.get('fixed_code', row.get('fix', row.get('corrected_code', ''))))
                
                # Skip empty or invalid entries
                if not buggy_code or not fixed_code or buggy_code == 'nan' or fixed_code == 'nan':
                    continue
                
                # Clean the code
                buggy_code = self.clean_code(buggy_code)
                fixed_code = self.clean_code(fixed_code)
                
                if buggy_code and fixed_code and buggy_code != fixed_code:
                    buggy_codes.append(buggy_code)
                    fixed_codes.append(fixed_code)
                    confidences.append(0.8)  # Default confidence
                    
            except Exception as e:
                print(f"Error processing row {index}: {e}")
                continue
        
        print(f"Processed {len(buggy_codes)} bug-fix pairs")
        return buggy_codes, fixed_codes, confidences
    
    def clean_code(self, code: str) -> str:
        """Clean and normalize code"""
        if not code:
            return ""
        
        # Remove extra whitespace
        code = code.strip()
        
        # Remove common prefixes/suffixes that might be in the dataset
        code = code.replace('```python', '').replace('```', '')
        
        # Normalize line endings
        code = code.replace('\r\n', '\n').replace('\r', '\n')
        
        return code
    
    def save_processed_data(self, buggy_codes: List[str], fixed_codes: List[str], 
                          confidences: List[float], output_file: str):
        """Save processed data to JSON file"""
        data = {
            'buggy_codes': buggy_codes,
            'fixed_codes': fixed_codes,
            'confidences': confidences,
            'total_pairs': len(buggy_codes)
        }
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"Processed data saved to {output_file}")
    
    def generate_synthetic_data(self, num_samples: int = 1000) -> Tuple[List[str], List[str], List[float]]:
        """Generate synthetic training data for testing"""
        print(f"Generating {num_samples} synthetic bug-fix pairs...")
        
        buggy_codes = []
        fixed_codes = []
        confidences = []
        
        # Common Python bug patterns
        patterns = [
            ("print 'Hello'", "print('Hello')", 0.9),
            ("print x", "print(x)", 0.9),
            ("print \"test\"", "print(\"test\")", 0.9),
            ("if x > 5", "if x > 5:", 0.8),
            ("if condition", "if condition:", 0.8),
            ("for i in range(10)", "for i in range(10):", 0.8),
            ("for item in list", "for item in list:", 0.8),
            ("while True", "while True:", 0.8),
            ("while condition", "while condition:", 0.8),
            ("def my_function()", "def my_function():", 0.9),
            ("def func()", "def func():", 0.9),
            ("class MyClass()", "class MyClass():", 0.9),
            ("class Test()", "class Test():", 0.9),
            ("if x == None", "if x is None", 0.7),
            ("if y != None", "if y is not None", 0.7),
            ("if var == None", "if var is None", 0.7),
            ("if var != None", "if var is not None", 0.7),
        ]
        
        # Generate variations
        for _ in range(num_samples):
            import random
            pattern = random.choice(patterns)
            
            # Add some variations
            buggy = pattern[0]
            fixed = pattern[1]
            confidence = pattern[2]
            
            # Sometimes add extra whitespace or comments
            if random.random() < 0.3:
                buggy = f"  {buggy}  # comment"
                fixed = f"  {fixed}  # comment"
            
            buggy_codes.append(buggy)
            fixed_codes.append(fixed)
            confidences.append(confidence)
        
        print(f"Generated {len(buggy_codes)} synthetic samples")
        return buggy_codes, fixed_codes, confidences

def main():
    parser = argparse.ArgumentParser(description='Process Python bug-fix dataset')
    parser.add_argument('--download', action='store_true', help='Download Kaggle dataset')
    parser.add_argument('--process', type=str, help='Process CSV file')
    parser.add_argument('--synthetic', type=int, default=1000, help='Generate synthetic data')
    parser.add_argument('--output', type=str, default='./data/processed_data.json', help='Output file')
    parser.add_argument('--data-dir', type=str, default='./data', help='Data directory')
    
    args = parser.parse_args()
    
    processor = DatasetProcessor(args.data_dir)
    
    if args.download:
        processor.download_kaggle_dataset("", "")  # Add your Kaggle credentials
    
    elif args.process:
        buggy_codes, fixed_codes, confidences = processor.process_dataset(args.process)
        processor.save_processed_data(buggy_codes, fixed_codes, confidences, args.output)
    
    elif args.synthetic:
        buggy_codes, fixed_codes, confidences = processor.generate_synthetic_data(args.synthetic)
        processor.save_processed_data(buggy_codes, fixed_codes, confidences, args.output)
    
    else:
        print("Please specify --download, --process, or --synthetic")

if __name__ == "__main__":
    main()
