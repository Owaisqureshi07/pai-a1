# Programming for AI - Assignment 01

## Student Marks Analysis

### Part A: Virtual Environment

Commands used:

1. Created project folder: pai-a1
2. Installed uv:
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

3. Checked uv:
   uv --version

4. Created virtual environment:
   uv venv

5. Activated virtual environment:
   .\.venv\Scripts\Activate.ps1

### Why is a virtual environment needed?

A virtual environment keeps project libraries separate from other Python projects.
It prevents package version conflicts and helps maintain a clean project setup.

### Part B: Libraries

Installed libraries:
- NumPy
- Pandas
- Matplotlib

Packages are saved in requirements.txt.