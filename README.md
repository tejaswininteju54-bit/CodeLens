# CodeLens
HEAD

## Overview

CodeLens is an AI-powered web application designed to analyze source code from public GitHub repositories. It helps developers understand code functionality, identify potential bugs and risks, and explore possible improvements through AI-generated insights.

## Features

- GitHub Repository Analysis: Analyzes source code from publicly accessible GitHub repositories.
- AI-Powered Code Insights: Provides explanations of code functionality, potential risks, and suggested improvements.
- Structured Analysis Results: Presents analysis in organized sections for improved readability.
- Error Handling: Displays appropriate error messages for invalid or inaccessible repositories and connection issues.
- Web-Based Interface: Provides an interface for submitting repository URLs and viewing analysis results.

## Technologies Used

- Frontend: HTML, CSS, JavaScript
- Backend: Python
- AI Integration: OpenRouter API
- AI Model: OpenAI GPT-4o mini (`openai/gpt-4o-mini`)

## Project Structure

```text
CodeLens/
├── index.html
├── style.css
├── app.py
├── app_backup.py
├── app_old.py
├── .env
└── README.md
```

## File Descriptions

- `index.html`: Implements the web interface and frontend functionality.
- `style.css`: Defines the appearance and layout of the application.
- `app.py`: Implements the Python backend and AI analysis functionality.
- `app_backup.py` and `app_old.py`: Contain backup or previous versions of the application.
- `.env`: Stores local environment configuration, including the API key. This file must not be uploaded to a public repository.
- `README.md`: Documents the project, its features, and setup instructions.

## Prerequisites

Before running CodeLens, ensure that you have the following:

- Python 3 installed on your system.
- The Python packages required by the application.
- An OpenRouter API key with access to the configured AI model.
- An active internet connection for repository access and AI requests.

## Installation and Setup

### 1. Open the Project Directory

Open a terminal in the CodeLens project directory.

### 2. Install Dependencies

Install the required Python packages using the following command:

```bash
pip install requests python-dotenv
```

Install any additional packages required by the application, if applicable.

### 3. Configure the API Key

Create or update the `.env` file in the project directory with the following configuration:

```env
OPENROUTER_API_KEY=your_api_key_here
```

Replace the placeholder with your own API key. Keep the key confidential and do not upload the `.env` file to a public repository.

### 4. Start the Backend

Run the following command in the terminal:

```bash
python app.py
```

The backend should be available at:

`http://localhost:8000`

### 5. Open the Application

Open `index.html` using the frontend workflow configured for the project. Keep the Python backend running while using CodeLens.

## Example Usage

The following public GitHub repository can be used to test CodeLens:

`https://github.com/psf/requests`

Enter the repository URL in the CodeLens interface and select Analyze with AI.

The application generates an AI-based explanation of the available source code, potential risks, and suggested improvements.

## Limitations

- Analysis depends on repository accessibility and the source files supported by the application.
- AI-generated findings may contain inaccuracies or identify potential risks that are not actual defects.
- Suggested improvements should be reviewed and tested before implementation.
- Successful analysis requires a running backend, network connectivity, and a valid API configuration.

## Security Considerations

- Keep API keys and other credentials confidential.
- Do not upload `.env` or files containing sensitive configuration to public repositories.
- Review AI-generated recommendations before applying them to production code.

## Future Enhancements

- Expand support for additional programming languages and repository structures.
- Improve the accuracy and reliability of code analysis.
- Introduce automated tests for frontend and backend functionality.
- Enhance the presentation and navigation of analysis results.

## Project Status

CodeLens is an ongoing project focused on improving code comprehension and supporting software development through AI-assisted code analysis.

