# Triaging Project

## Mac Installation

Open Terminal in the project directory:

```bash
cd Triaging_project

python3 -m venv myenv

source myenv/bin/activate

python -m pip install --upgrade pip

python -m pip install -r requirements.txt
```

## Windows Installation

Open PowerShell in the project directory:

```powershell
cd Triaging_project

py -3.12 -m venv myenv

.\myenv\Scripts\Activate.ps1

python -m pip install --upgrade pip

python -m pip install -r requirements.txt
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again.

## Run the Application (Mac & Windows)

From the project root, with the environment activated:

```bash
python -m streamlit run app/streamlit_app.py
```
