# CodeLens

**An AI-powered GitHub repository explorer and code analysis tool.**

CodeLens helps developers inspect public GitHub repositories, browse their files, view source code, and request AI-assisted explanations and review suggestions for individual files.

> CodeLens is a learning and developer-assistance project. AI-generated feedback may be incomplete or incorrect and should always be reviewed by a developer.

## Features

- **GitHub repository lookup** — enter a public GitHub repository URL to retrieve repository information.
- **Repository file explorer** — view the repository's file list and detected programming languages.
- **Source-code viewer** — open supported source files directly in the interface.
- **In-file search** — search for text within the selected source file.
- **Copy source code** — copy the displayed file contents.
- **AI-assisted code review** — send a selected file's source code to the configured OpenRouter model for an explanation, potential issues, and improvement suggestions.
- **Input and API error messages** — show useful messages for invalid, unavailable, or inaccessible repositories and failed requests.

## Screenshots

### Repository input and validation

![CodeLens repository input screen](assets/screenshots/repository-form.png)

*The supplied screenshot shows the repository input area and its validation/error message. It is not a screenshot of a successful analysis result.*

## Technology stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python standard-library HTTP server |
| GitHub data | GitHub REST API |
| AI integration | OpenRouter API |
| Config | `python-dotenv` and environment variables |

The default AI model configured by the backend is `openai/gpt-4o-mini`. You can override it with the `OPENROUTER_MODEL` environment variable.

## Project structure

```text
CodeLens/
├── app.py
├── index.html
├── style.css
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements

- Python 3.9 or later
- A modern web browser
- An OpenRouter API key to use AI code analysis
- Internet access to reach the GitHub and OpenRouter APIs

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/tejaswininteju54-bit/CodeLens.git
cd CodeLens
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can use Command Prompt instead:

```bat
.venv\Scripts\activate.bat
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure your OpenRouter API key

Create a file named `.env` in the project root:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
```

Optional model override:

```env
OPENROUTER_MODEL=openai/gpt-4o-mini
```

Keep `.env` private. Never commit API keys or other credentials to GitHub.

### 5. Start the backend

```bash
python app.py
```

The backend starts at:

```text
http://localhost:8000
```

You can check whether it is responding by opening:

```text
http://localhost:8000/api/health
```

### 6. Open the frontend

With the backend still running, open `index.html` using the VS Code Live Server extension (or another local static-file server).

The current frontend calls the backend at `http://localhost:8000`. This is the local-development configuration; a public deployment requires a separate frontend API URL configuration and hosting setup.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Check backend availability |
| GET | `/api/repository?url=...` | Retrieve repository details, files, and detected languages |
| GET | `/api/source?url=...&path=...` | Retrieve a file's source code |
| POST | `/api/analyze` | Request AI-assisted analysis of submitted source code |

## Example repository to try

Use a public repository such as:

```text
https://github.com/psf/requests
```

Enter the URL in CodeLens, inspect the repository files, open a supported source file, and select **Analyze with AI**.

## Security and responsible use

- Keep your OpenRouter API key in `.env`; do not place it in frontend JavaScript.
- Do not commit `.env`, virtual environments, or local secrets.
- CodeLens currently targets public GitHub repositories; it does not provide authenticated access to private repositories.
- Treat source code from external repositories as untrusted input.
- AI analysis is advisory, not a guarantee that code is correct, secure, or free of defects.
- Review and test suggestions before applying them.

## Current status

The local application has been manually exercised with a public repository and an invalid or inaccessible repository URL. Automated backend tests and public deployment are planned improvements and are not yet documented as completed features.

## Future improvements

- Add automated backend tests.
- Improve the layout and readability of AI analysis results.
- Configure environment-based frontend/backend URLs.
- Deploy the application for public access.
- Add more detailed screenshots and usage examples.
