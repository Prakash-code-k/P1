from setuptools import find_packages,setup
from typing import List

HYPEN_E_DOT='-e .'
def get_requirements(file_path:str) -> List[str]:
    with open(file_path) as file_obj:
        requirements=file_obj.readlines()
        requirements=[req.replace('\n','') for req in requirements]
        if HYPEN_E_DOT in requirements:
            requirements.remove(HYPEN_E_DOT)
    return requirements

setup(
    name='MLproject',
    version='0.0.1',
    author='Catalyst',
    author_email='toomuchcoffee404@gmail.com',
    packages=find_packages(),
    # install_requires=[...]
    install_requires=get_requirements('requirements.txt')
)

# from setuptools import setup, find_packages
# from pathlib import Path
# def get_requirements(file_path):
#     requirements = []
#     for line in Path(file_path).read_text().splitlines():
#         line = line.strip()
#         # remove comments
#         line = line.split("#")[0].strip()
#         # skip empty lines
#         if not line:
#             continue
#         # skip editable install line like: -e .
#         if line.startswith("-e"):
#             continue
#         requirements.append(line)
#     return requirements
# setup(
#     name="MLproject",
#     version="0.0.1",
#     author="Prakash",
#     packages=find_packages(),
#     install_requires=get_requirements("requirements.txt")
# )