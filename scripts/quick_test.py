#!/usr/bin/env python3
"""
Quick test script to verify the agent works with minimal training steps.
This runs only a few iterations to test functionality without waiting hours.
"""
from __future__ import division, print_function
import random
import tensorflow as tf

# Enable TensorFlow 2.x compatibility mode for TF 1.x code
if hasattr(tf, 'compat'):
    tf.compat.v1.disable_eager_execution()
    tf = tf.compat.v1

import os
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.models.agent import Agent
from src.environment import Environ

# Set random seed
tf.set_random_seed(123)
random.seed(123)

def main():
    print("=" * 60)
    print("Quick Test - DQN Agent")
    print("=" * 60)
    print("\nThis will run a minimal test with only a few training steps.")
    print("For full training, use: python3 main.py\n")
    
    up_lanes = [3.5/2, 3.5/2 + 3.5, 250+3.5/2, 250+3.5+3.5/2, 500+3.5/2, 500+3.5+3.5/2]
    down_lanes = [250-3.5-3.5/2, 250-3.5/2, 500-3.5-3.5/2, 500-3.5/2, 750-3.5-3.5/2, 750-3.5/2]
    left_lanes = [3.5/2, 3.5/2 + 3.5, 433+3.5/2, 433+3.5+3.5/2, 866+3.5/2, 866+3.5+3.5/2]
    right_lanes = [433-3.5-3.5/2, 433-3.5/2, 866-3.5-3.5/2, 866-3.5/2, 1299-3.5-3.5/2, 1299-3.5/2]
    width = 750
    height = 1299
    
    print("Creating environment...")
    Env = Environ(down_lanes, up_lanes, left_lanes, right_lanes, width, height)
    Env.new_random_game()
    print(f"✓ Environment created with {len(Env.vehicles)} vehicles")
    
    config = tf.ConfigProto()
    config.gpu_options.allow_growth = True
    
    print("\nInitializing agent...")
    with tf.Session(config=config) as sess:
        config = []
        agent = Agent(config, Env, sess)
        print("✓ Agent initialized")
        
        # Modify max_step for quick test
        original_max_step = agent.max_step
        agent.max_step = 100  # Only 100 steps for quick test
        
        print(f"\nStarting quick training (max {agent.max_step} steps)...")
        print("(Original code uses 10000 steps, which takes hours)")
        
        try:
            # Run a very short training
            agent.train()
            print("\n✓ Training completed successfully!")
            print("\nThe agent is working correctly.")
            print("To run full training, execute: python3 main.py")
        except KeyboardInterrupt:
            print("\n\nTraining interrupted by user.")
        except Exception as e:
            print(f"\n✗ Error during training: {e}")
            import traceback
            traceback.print_exc()
            return False
        
        # Restore original max_step
        agent.max_step = original_max_step
    
    print("\n" + "=" * 60)
    print("Quick test completed!")
    print("=" * 60)
    return True

if __name__ == '__main__':
    success = main()
    exit(0 if success else 1)

