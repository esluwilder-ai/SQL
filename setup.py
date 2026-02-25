# setup.py
# Author: Wilder Espinoza Luna
# License: MIT

from setuptools import setup, find_packages

setup(
    name="ds_project",
    version="1.0.0",
    description="Python for Data Science: Foundational to Advanced",
    author="Wilder Espinoza Luna",
    license="MIT",
    python_requires=">=3.10",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "numpy>=1.24",
        "pandas>=2.0",
        "matplotlib>=3.7",
        "seaborn>=0.12",
        "scikit-learn>=1.3",
        "scipy>=1.11",
        "torch>=2.0",
        "optuna>=3.3",
        "mlflow>=2.7",
    ],
)
