from setuptools import find_packages, setup


setup(
    name="account-maker",
    version="1.1.0",
    packages=find_packages(exclude=("tests", "tests.*", "*.tests", "*.tests.*")),
    install_requires=[
        "Flask==2.3.3",
        "cryptography==44.0.3",
    ],
    entry_points={
        "console_scripts": [
            "account-maker=account_maker.main:main",
        ],
    },
    python_requires=">=3.8",
)
