# DevOps Demo: Flask CI/CD Pipeline

A simple Flask app with an automated CI/CD pipeline. Every `git push` triggers testing, Docker build and deployment.

**Live URL:** <unga-render-url>

## Architecture

```
Developer (VS Code)
        │  git push
        ▼
GitHub Repository
        ├── GitHub Actions: pytest → Docker build → container test
        ├── Render: auto deploy → Live URL
        └── Jenkins: checkout → install → pytest
```

## Tech Stack

- **App:** Python, Flask
- **Testing:** pytest
- **Containerization:** Docker
- **CI:** GitHub Actions, Jenkins
- **Deployment:** Render
- **Version Control:** Git, GitHub

## Project Structure

```
devops-demo/
├── app.py                        # Flask application
├── test_app.py                   # pytest tests
├── requirements.txt              # Python dependencies
├── Dockerfile                    # Docker image definition
├── Jenkinsfile                   # Jenkins pipeline
└── .github/workflows/docker.yml  # GitHub Actions workflow
```

## Pipeline Stages

### GitHub Actions
1. Checkout code
2. Install dependencies
3. Run pytest
4. Build Docker image
5. Run container and test with curl

### Jenkins
1. Checkout code from GitHub
2. Install dependencies
3. Run pytest
4. Deploy (handled by Render auto-deploy)

### Render
Automatically builds the Dockerfile and deploys on every push to `main`.

## Run Locally

```bash
pip install -r requirements.txt
python app.py
```
Open http://localhost:5000

## Run with Docker

```bash
docker build -t devops-demo .
docker run -d -p 5000:5000 devops-demo
```

## Run Tests

```bash
python -m pytest
```

## Screenshots

(Add screenshots here)

## What I Learned

- Building a CI/CD pipeline end to end
- Containerizing an app with Docker
- Writing GitHub Actions workflows and Jenkins pipelines
- Automated testing with pytest
- Deploying to the cloud with Render
- Troubleshooting real issues (Git auth, network timeouts, WSL, Device Guard restrictions)
