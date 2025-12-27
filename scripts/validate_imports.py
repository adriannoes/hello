#!/usr/bin/env python3
"""
Script to validate that all imports are working correctly after reorganization.
"""
from __future__ import print_function
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

def test_imports():
    """Test all imports."""
    print("=" * 60)
    print("Validating Imports")
    print("=" * 60)
    
    errors = []
    
    # Test environment import
    try:
        from src.environment import Environ
        print("✓ src.environment.Environ")
    except Exception as e:
        print(f"✗ src.environment.Environ: {e}")
        errors.append(f"Environment: {e}")
    
    # Test base model import
    try:
        from src.models.base import BaseModel
        print("✓ src.models.base.BaseModel")
    except Exception as e:
        print(f"✗ src.models.base.BaseModel: {e}")
        errors.append(f"BaseModel: {e}")
    
    # Test agent import
    try:
        from src.models.agent import Agent
        print("✓ src.models.agent.Agent")
    except Exception as e:
        print(f"✗ src.models.agent.Agent: {e}")
        errors.append(f"Agent: {e}")
    
    # Test utils imports
    try:
        from src.utils.replay_memory import ReplayMemory
        print("✓ src.utils.replay_memory.ReplayMemory")
    except Exception as e:
        print(f"✗ src.utils.replay_memory.ReplayMemory: {e}")
        errors.append(f"ReplayMemory: {e}")
    
    try:
        from src.utils.utils import save_pkl, load_pkl
        print("✓ src.utils.utils (save_pkl, load_pkl)")
    except Exception as e:
        print(f"✗ src.utils.utils: {e}")
        errors.append(f"Utils: {e}")
    
    # Test baseline import
    try:
        import src.baselines.Baseline_random
        print("✓ src.baselines.Baseline_random")
    except Exception as e:
        print(f"✗ src.baselines.Baseline_random: {e}")
        errors.append(f"Baseline_random: {e}")
    
    print("\n" + "=" * 60)
    if errors:
        print("✗ Validation FAILED")
        print(f"Found {len(errors)} error(s):")
        for error in errors:
            print(f"  - {error}")
        return False
    else:
        print("✓ All imports validated successfully!")
        return True

if __name__ == '__main__':
    success = test_imports()
    sys.exit(0 if success else 1)

