# Cybersecurity Study Assistant

A Python command-line tool for reviewing cybersecurity topics. Enter a question and the program requests an explanation from an AI model.

## Requirements
- Python 3.9+
- An OpenAI API key and API access

## Run
Windows PowerShell:
```powershell
$env:OPENAI_API_KEY="your_api_key_here"
python app.py
```

macOS/Linux:
```bash
export OPENAI_API_KEY="your_api_key_here"
python3 app.py
```

The program reads the API key from an environment variable. Do not put the key in the source code or commit it to GitHub.

## Example questions
- What is the principle of least privilege?
- Explain the difference between authentication and authorization.
- What does a Linux file permission such as 755 mean?

## Intended use
Use the assistant for study and authorized lab learning. AI responses can be inaccurate, so verify important information with course materials and trusted technical references.
## Features

- Allows users to ask cybersecurity-related questions.
- Uses an AI model to generate explanations.
- Supports multiple questions during one session.
- Provides educational information about cybersecurity concepts.
- Handles missing API keys and connection errors.

## Installation Instructions

1. Install Python 3.9 or newer.
2. Download or clone the project repository.
3. Obtain an OpenAI API key.
4. Set the API key as an environment variable.
5. Open a terminal in the project folder.
6. Run the application using `python app.py` on Windows or `python3 app.py` on macOS/Linux.

## Usage Guide

1. Start the application from the terminal.
2. Enter a cybersecurity question when prompted.
3. Wait for the AI-generated explanation.
4. Enter another question to continue studying.
5. Follow the application's instructions to exit.

## Screenshots

- Application Startup: Shows the Cybersecurity Study Assistant running in PowerShell.
- Error Handling: Shows how the application responds when an API key is missing.
- Automated Tests: Shows the results of the three automated Python tests.

## Technologies Used

- Python 3
- OpenAI API
- OpenAI GPT-4o-mini model
- JSON
- Python standard libraries

## Future Enhancements

- Add a graphical user interface.
- Expand the range of cybersecurity topics.
- Improve response formatting.
- Include additional study resources.
- Add more testing features.
