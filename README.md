# Python for Data Science: Foundational to Advanced

**Author:** Wilder Espinoza Luna  
**License:** MIT  

---

## Overview

A structured, progressive Python project covering core Data Science workflows
from first principles to production-grade modeling pipelines. The codebase
follows competition and research-level conventions: typed signatures, reproducible
seeds, clean separation of concerns, and fully documented logic.

---

## Repository Structure

```
ds_project/
|
+-- data/
|   +-- raw/              Raw, immutable source data
|   +-- processed/        Cleaned and feature-engineered datasets
|
+-- notebooks/            Exploratory Jupyter notebooks (EDA, prototyping)
|
+-- src/
|   +-- basic/
|   |   +-- 01_data_types.py          Primitives, casting, strings
|   |   +-- 02_data_structures.py     Lists, dicts, sets, comprehensions
|   |   +-- 03_functions_oop.py       Functions, decorators, OOP, generators
|   |   +-- 04_numpy_core.py          Arrays, broadcasting, linear algebra
|   |
|   +-- intermediate/
|   |   +-- 01_pandas_eda.py          EDA pipeline with Pandas
|   |   +-- 02_visualization.py       Matplotlib and Seaborn
|   |   +-- 03_feature_engineering.py Encoding, scaling, PCA
|   |   +-- 04_statistics.py          Hypothesis testing, bootstrapping
|   |
|   +-- advanced/
|       +-- 01_ml_pipeline.py         Sklearn Pipeline, GridSearchCV, ensembles
|       +-- 02_deep_learning.py       PyTorch MLP with training utilities
|       +-- 03_hyperopt_tracking.py   Optuna + MLflow experiment tracking
|
+-- tests/
|   +-- test_preprocessing.py
|   +-- test_pipeline.py
|
+-- reports/
|   +-- figures/          Generated plots
|
+-- requirements.txt
+-- setup.py
+-- README.md
```

---

## Installation

```bash
git clone https://github.com/wilder-espinoza-luna/ds_project.git
cd ds_project

python -m venv .venv
source .venv/bin/activate        # Linux / macOS
.venv\Scripts\activate           # Windows

pip install -r requirements.txt
```

---

## Running Tests

```bash
pytest tests/ -v --tb=short
```

---

## Curriculum

| Level        | Module                   | Topics Covered                                          |
|--------------|--------------------------|----------------------------------------------------------|
| Basic        | 01_data_types            | int, float, str, bool, casting, f-strings, control flow |
| Basic        | 02_data_structures       | list, dict, set, tuple, namedtuple, Counter, deque       |
| Basic        | 03_functions_oop         | decorators, generators, dataclasses, context managers    |
| Basic        | 04_numpy_core            | vectorized ops, broadcasting, SVD, random generation     |
| Intermediate | 01_pandas_eda            | cleaning, groupby, merge, time series, apply             |
| Intermediate | 02_visualization         | subplots, heatmaps, violin, scatter, publication style   |
| Intermediate | 03_feature_engineering   | OHE, ordinal, target encoding (KFold), cyclical, PCA     |
| Intermediate | 04_statistics            | t-test, ANOVA, chi-square, bootstrap CI, power analysis  |
| Advanced     | 01_ml_pipeline           | ColumnTransformer, CV, GridSearchCV, VotingClassifier    |
| Advanced     | 02_deep_learning         | PyTorch Dataset, MLP, early stopping, LR scheduler       |
| Advanced     | 03_hyperopt_tracking     | Optuna TPE + pruning, MLflow runs and model registry     |

---

## License

MIT License. Copyright (c) 2024 Wilder Espinoza Luna.
