@echo off
echo Setting up Telugu AI Voice Assistant environment...

echo Creating virtual environment...
python -m venv venv

echo Activating virtual environment and installing dependencies...
call venv\Scripts\activate
pip install --upgrade pip
pip install -r backend\requirements.txt

echo Setup complete!
echo Please update the .env file with your API keys.
echo Run 'venv\Scripts\activate' to activate the environment.
