# Project Structure

This document describes the codebase organization of the project.

## Overview

```
.
├── src/                    # Main source code
│   ├── models/            # Machine learning models
│   ├── environment/       # Simulation environment
│   ├── utils/             # Utilities and helpers
│   └── baselines/         # Baseline implementations
├── scripts/               # Execution scripts
├── data/                  # Data and results
│   ├── weights/          # Model weights
│   └── results/          # Execution results
├── figures/               # Figures and graphs
└── docs/                  # Documentation
```

## Details

### `src/` - Source Code

#### `src/models/`
Contains machine learning models:
- **agent.py**: DQN/Double DQN agent implementation
- **base.py**: Base class for models

#### `src/environment/`
Contains simulation environment:
- **Environment.py**: V2V communication simulation environment

#### `src/utils/`
Contains utilities:
- **replay_memory.py**: Experience replay memory
- **utils.py**: Helper functions (save/load pickle)

#### `src/baselines/`
Contains baseline implementations:
- **Baseline_random.py**: Random baseline

### `scripts/` - Execution Scripts

- **main.py**: Main script for full training
- **quick_test.py**: Quick test with few iterations
- **test_setup.py**: Dependency verification
- **validate_imports.py**: Import validation

### `data/` - Data

- **weights/**: Trained model weights
- **results/**: Execution results (logs, metrics, etc.)

### `figures/` - Figures

Contains all generated images and graphs:
- **MR_vs_NV.png**: Sum rate of V2I vs number of vehicles
- **S_V2V_link_VS_NV.png**: Probability of satisfied V2V links
- **dqn.png**: Power level selection probability (DQN)
- **ddqn.png**: Power level selection probability (Double DQN)

### `docs/` - Documentation

- **INSTALL.md**: Detailed installation guide
- **STRUCTURE.md**: This file

## Imports

All imports should use absolute paths from `src/`:

```python
from src.environment import Environ
from src.models.agent import Agent
from src.models.base import BaseModel
from src.utils.replay_memory import ReplayMemory
from src.utils.utils import save_pkl, load_pkl
```

## File Paths

- Saved models: `data/weights/`
- Checkpoints: `data/checkpoints/`
- Results: `data/results/`
- Figures: `figures/`
