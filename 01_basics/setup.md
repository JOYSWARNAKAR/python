# Python Virtual Environment (venv)

## Linux / macOS

### 1. Create a virtual environment

```bash
python3 -m venv .venv
```

### 2. Activate it

```bash
source .venv/bin/activate
```

### 3. Deactivate it when finished

```bash
deactivate
```

## PowerShell (Windows)

### 1. Create a virtual environment

```powershell
py -m venv .venv
```

### 2. Activate it

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Deactivate it when finished

```powershell
deactivate
```

## Install packages

After activation, install packages with:

```bash
python -m pip install <package-name>
```
