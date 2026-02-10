from setuptools import setup, find_packages

setup(
    name="lowbitragg",
    version="0.1.0",
    description="A resource-aware wrapper that enables efficient Retrieval-Augmented Generation using low-precision language models.",
    author="Jules",
    packages=find_packages(),
    install_requires=[
        "numpy",
    ],
    python_requires=">=3.10",
)
