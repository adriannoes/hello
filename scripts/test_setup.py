#!/usr/bin/env python3
"""
Script to test if the environment is properly set up for running the DQN agent.
"""
from __future__ import print_function

def test_imports():
    """Test if all required modules can be imported."""
    print("Testing imports...")
    
    try:
        import numpy as np
        print("✓ numpy:", np.__version__)
    except ImportError as e:
        print("✗ numpy: NOT INSTALLED")
        return False
    
    try:
        import matplotlib
        print("✓ matplotlib:", matplotlib.__version__)
    except ImportError as e:
        print("✗ matplotlib: NOT INSTALLED")
        return False
    
    try:
        import tensorflow as tf
        print("✓ tensorflow:", tf.__version__)
        # Check if it's TF 1.x or 2.x
        if tf.__version__.startswith('1.'):
            print("  → TensorFlow 1.x detected (compatible)")
        elif tf.__version__.startswith('2.'):
            print("  ⚠ TensorFlow 2.x detected (may need code adaptation)")
    except ImportError as e:
        print("✗ tensorflow: NOT INSTALLED")
        return False
    
    try:
        import os
        import sys
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
        from src.environment import Environ
        print("✓ Environment module: OK")
    except ImportError as e:
        print("✗ Environment module: ERROR -", str(e))
        return False
    
    try:
        from src.models.base import BaseModel
        print("✓ base module: OK")
    except ImportError as e:
        print("✗ base module: ERROR -", str(e))
        return False
    
    try:
        from src.utils.replay_memory import ReplayMemory
        print("✓ replay_memory module: OK")
    except ImportError as e:
        print("✗ replay_memory module: ERROR -", str(e))
        return False
    
    try:
        from src.utils.utils import save_pkl, load_pkl
        print("✓ utils module: OK")
    except ImportError as e:
        print("✗ utils module: ERROR -", str(e))
        return False
    
    return True

def test_environment_creation():
    """Test if we can create a basic environment."""
    print("\nTesting environment creation...")
    try:
        import os
        import sys
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
        from src.environment import Environ
        import numpy as np
        
        up_lanes = [3.5/2, 3.5/2 + 3.5, 250+3.5/2, 250+3.5+3.5/2, 500+3.5/2, 500+3.5+3.5/2]
        down_lanes = [250-3.5-3.5/2, 250-3.5/2, 500-3.5-3.5/2, 500-3.5/2, 750-3.5-3.5/2, 750-3.5/2]
        left_lanes = [3.5/2, 3.5/2 + 3.5, 433+3.5/2, 433+3.5+3.5/2, 866+3.5/2, 866+3.5+3.5/2]
        right_lanes = [433-3.5-3.5/2, 433-3.5/2, 866-3.5-3.5/2, 866-3.5/2, 1299-3.5-3.5/2, 1299-3.5/2]
        width = 750
        height = 1299
        
        Env = Environ(down_lanes, up_lanes, left_lanes, right_lanes, width, height)
        Env.new_random_game()
        print("✓ Environment created successfully")
        print(f"  → Number of vehicles: {len(Env.vehicles)}")
        return True
    except Exception as e:
        print("✗ Environment creation failed:", str(e))
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    print("=" * 60)
    print("DQN Agent Setup Test")
    print("=" * 60)
    
    imports_ok = test_imports()
    
    if imports_ok:
        env_ok = test_environment_creation()
        
        if env_ok:
            print("\n" + "=" * 60)
            print("✓ All tests passed! Environment is ready.")
            print("=" * 60)
            print("\nYou can now run the agent with:")
            print("  python3 main.py")
            print("\nOr directly:")
            print("  python3 agent.py")
        else:
            print("\n" + "=" * 60)
            print("✗ Environment test failed. Check the errors above.")
            print("=" * 60)
    else:
        print("\n" + "=" * 60)
        print("✗ Import test failed. Please install dependencies:")
        print("  pip3 install -r requirement.txt")
        print("=" * 60)
        print("\nNOTE: This code requires TensorFlow 1.x which is not compatible")
        print("with Python 3.13. Consider using Python 3.9 or 3.10, or adapt")
        print("the code to use TensorFlow 2.x with compatibility mode.")

