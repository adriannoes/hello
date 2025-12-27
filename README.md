# Deep Reinforcement Learning based Resource Allocation for V2V Communications

This repository contains the implementation of `double deep-Q learning` reinforcement learning algorithm for resource allocation in vehicle-to-vehicle communication, based on the research paper ["Deep Reinforcement Learning based Resource Allocation for V2V Communications"](https://ieeexplore.ieee.org/document/8633948) by Hao Ye, Geoffrey Ye Li, and Biing-Hwang Fred Juang.

The original code was developed by [IIT-lab, Paper-with-Code-of-Wireless-communication-Based-on-DL](https://github.com/haoyye/ResourceAllocationReinforcementLearning) which implements `deep-q learning`.

Some modifications have been made to the code to reproduce the research paper results.

## Project Structure

```
.
├── src/                    # Main source code
│   ├── models/            # Models (Agent, BaseModel)
│   ├── environment/       # V2V simulation environment
│   ├── utils/             # Utilities (replay memory, helpers)
│   └── baselines/         # Baseline implementations
├── scripts/               # Execution scripts
│   ├── main.py           # Main training script
│   ├── quick_test.py     # Quick test
│   └── test_setup.py     # Dependency verification
├── data/                  # Data and results
│   ├── weights/          # Trained model weights
│   └── results/          # Execution results
├── figures/               # Figures and graphs
├── docs/                  # Additional documentation
└── requirement.txt       # Project dependencies
```

# Installation and Usage

## Requirements

- Python 3.9, 3.10, or 3.13 (compatible with TensorFlow 2.x)
- pip3

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/Engineer1999/Double-Deep-Q-Learning-for-Resource-Allocation.git
cd Double-Deep-Q-Learning-for-Resource-Allocation
```

### 2. Install dependencies
```bash
pip3 install -r requirement.txt
```

**Note**: The code has been adapted to work with TensorFlow 2.x (compatible with Python 3.13). If you are using Python 3.9 or 3.10, you can use the original TensorFlow 1.x.

### 3. Test installation
```bash
python3 scripts/test_setup.py
```

This script verifies that all dependencies are correctly installed.

## Execution

### Quick Test (Recommended to verify functionality)
To quickly test if the code is working without waiting hours:

```bash
python3 scripts/quick_test.py
```

This script runs only a few iterations (100 steps) to verify basic functionality.

### Full Training
To run the complete training:

```bash
python3 scripts/main.py
```

**Warning**: Running this code requires a considerable amount of time (36 hours on i7 7th generation).

## Tips and Tricks

### Save terminal output
Use the commands below to save terminal output to a .txt file. This will be helpful while debugging the code.

```bash
python3 scripts/main.py 2>&1 | tee data/results/output.txt
```

### Virtual Environment (Recommended)
It is recommended to use a virtual environment to isolate dependencies:

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

pip install -r requirement.txt
```

For more details, see the file `docs/INSTALL.md`.

## Module Structure

### Models (`src/models/`)
- **Agent**: DQN/Double DQN agent implementation
- **BaseModel**: Base class for models

### Environment (`src/environment/`)
- **Environ**: V2V communication simulation environment

### Utils (`src/utils/`)
- **ReplayMemory**: Experience replay memory
- **utils**: Helper functions (save/load pickle)

### Baselines (`src/baselines/`)
- **Baseline_random**: Random baseline implementation

# Results Reproduced Using Deep-Q Learning

## Sum Rate of V2I vs Number of Vehicles

| ![](figures/MR_vs_NV.png) |
|:--:|
| *Figure-1* |


> The figure above shows the sum rate of V2I vs the number of vehicles. From the figure, we can infer that, with the increase in the number of vehicles, the number of V2V links increases, as a result, the interference with the V2I link grows, therefore the V2I capacity will drop.


## Probability of Satisfied V2V Links vs Number of Vehicles

| ![](figures/S_V2V_link_VS_NV.png) |
|:--:|
| *Figure-2* |

>The given figure shows the probability that V2V links satisfy the latency constraint versus the number of vehicles. From the figure, we can infer that, with the increase in the number of vehicles, V2V links increase, as a result, it is more difficult to ensure every vehicle satisfies the latency constraint.

## Probability of Power Level Selection with Remaining Transmission Time

| ![](figures/dqn.png) |
|:--:|
| *Figure-3* |

> The figure above shows the probability for the agent to choose power levels with different time left for transmission. In general, the probability for the agent to choose the maximum power is low when there is abundant time for transmission, while the agent will select the maximum power with a high probability to ensure satisfying the V2V latency constraint when only a small amount of time is left. However, when only 10 ms is left, the probability for choosing the maximum power level suddenly drops to about 0.6 because the agent learns that even with the maximum power the latency constraints will be violated with high probability and switching to a lower power will get more reward by reducing interference to the V2I and other V2V links.

> Therefore, we can infer that the improvement of the deep reinforcement learning based approach comes from learning the implicit relationship between the state and the reward function.


# Effect of Double Deep-Q Learning

## Probability of Power Level Selection with Remaining Transmission Time

| ![](figures/ddqn.png) |
|:--:|
| *Figure-4* |


> Figure-4 shows the probability for the agent to choose power levels with different time left for transmission when Double-Deep Q-Learning is used. The probability for the agent to choose the maximum power is decreased compared to figure-3 when there is abundant time for transmission. Also, the probability of selecting maximum power to ensure the V2V latency constraint when a small amount of time is left is increased.

> Apart from this, when the agent has abundant time for transmission it will select low power transmission to reduce resource usage.
