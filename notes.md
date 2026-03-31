 ## To convert a project into a library(installable python package)
 uv pip install -e .

 ## Create config.py in srcc, specificaaally where there is an __init__.py

 ## To add in pyproject.toml
[tool.setuptools]
package-dir = {"" = "src"}

[tool.setuptools.packages.find]
where = ["src"]