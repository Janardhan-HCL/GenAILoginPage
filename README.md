# QA Practice Hub Form Tests

Pytest and Playwright tests for the login and registration forms on
[QA Practice Hub](https://qapracticehub.com/#forms). The browser fixture launches
Google Chrome in headless mode.

## Setup on Windows

Use Python 3.8 or newer. From the project directory, create a virtual environment
if you do not already have one:

```powershell
py -3.8 -m venv venv
```

Install the project dependencies and Playwright's Chrome browser:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m playwright install chrome
```

The commands use the virtual environment's Python directly, so PowerShell script
activation is not required.

## Run the tests

```powershell
.\venv\Scripts\python.exe -m pytest
```

The suite covers successful and invalid login, empty login and registration
submissions, required-field attributes, and successful registration.
