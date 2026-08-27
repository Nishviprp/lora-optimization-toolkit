from setuptools import setup, find_packages

setup(
    name="lora-optimization-toolkit",
    version="0.1.0",
    description="Automated rank allocation for cost-efficient LoRA fine-tuning",
    author="Nishvi Patel",
    license="MIT",
    packages=find_packages(),
    install_requires=[
        "torch>=2.0.0",
        "transformers>=4.30.0",
        "peft>=0.4.0",
        "datasets>=2.11.0",
    ],
    python_requires=">=3.8",
)