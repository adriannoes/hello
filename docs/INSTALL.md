# Installation Guide

## Requirements

This project originally requires Python 3.9 or 3.10 to work with TensorFlow 1.x.

**For Python 3.13**: The code has been adapted to use TensorFlow 2.x with compatibility mode.

## Installation

### Option 1: Using Python 3.9 or 3.10 (Recommended for original compatibility)

```bash
# Create virtual environment
python3.9 -m venv venv
# or
python3.10 -m venv venv

# Activate virtual environment
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirement.txt
```

### Option 2: Using Python 3.13 with TensorFlow 2.x (Adapted)

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # Linux/Mac

# Install updated dependencies
pip install numpy>=1.19.0 matplotlib>=3.3.0 tensorflow>=2.13.0
```

## Test Installation

Run the test script:

```bash
python3 scripts/test_setup.py
```

## Run the Agent

```bash
# Using main.py
python3 scripts/main.py

# Or using quick test
python3 scripts/quick_test.py
```

## Notes

- Full training can take up to 36 hours on an i7 7th generation
- For quick tests, you can modify the number of steps in the code
- Use `python3 scripts/main.py 2>&1 | tee data/results/output.txt` to save output
