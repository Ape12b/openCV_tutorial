"""Package metadata for the OpenCV notebook archive."""
from pathlib import Path
from setuptools import find_packages, setup


def get_requirements(req_path):
    return [
        line.strip()
        for line in Path(req_path).read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
        and not line.strip().startswith("-e ")
    ]


setup(
    name="opencv_tutorial",
    version="0.0.1",
    author="Apratim",
    packages=find_packages(),
    install_requires=get_requirements(Path(__file__).with_name("requirements.txt")),
)
