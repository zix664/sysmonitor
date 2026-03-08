from setuptools import setup

setup(
    name="sysmon",
    version="0.1.0",
    packages=["sysmon"],
    install_requires=[
        "psutil",
    ],
    entry_points={
        "console_scripts": [
            "sysmon=sysmon.cli:run",
        ],
    },
)
