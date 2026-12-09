# Kaleem Hussaini — Python Flask Portfolio

A responsive personal portfolio built with Python, Flask, HTML, CSS and JavaScript. It includes a Dockerfile and a GitHub Actions workflow to build and publish the container image to Docker Hub.

## Project structure

```text
kaleem-portfolio/
├── app/
│   ├── __init__.py
│   └── routes.py
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── projects.html
│   └── contact.html
├── static/
│   ├── css/style.css
│   ├── js/main.js
│   ├── images/kaleem-hussaini.jpg
│   └── files/Kaleem_Hussaini_CV.pdf
├── .github/workflows/docker-build.yml
├── Dockerfile
├── requirements.txt
└── run.py
```

## Run locally without Docker

Python is needed to run the Flask app directly. Docker is not needed for this method.

```bash
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install and run:

```bash
pip install -r requirements.txt
python run.py
```

Open `http://127.0.0.1:8000`. Health check: `http://127.0.0.1:8000/health`.

## Docker build and run (on a machine or cloud runner with Docker)

```bash
docker build -t kaleem-portfolio .
docker run --rm -p 8000:8000 kaleem-portfolio
```

Open `http://localhost:8000`.

## Publish the image with GitHub Actions — no Docker installation on your PC

1. Create a GitHub repository, for example `kaleem-portfolio`, and upload the contents of this folder to the repository root.
2. Create a Docker Hub repository named `kaleem-portfolio`.
3. In Docker Hub, create an access token with read/write permissions.
4. In GitHub repository → Settings → Secrets and variables → Actions, add:
   - `DOCKERHUB_USERNAME` = your Docker Hub username
   - `DOCKERHUB_TOKEN` = the Docker Hub access token
5. Push/commit to the `main` branch. The workflow `.github/workflows/docker-build.yml` builds and pushes:
   `YOUR_DOCKERHUB_USERNAME/kaleem-portfolio:latest`
6. Check the GitHub Actions tab for a green check mark and verify the image appears in Docker Hub.

Never put your Docker Hub token in source code, README files or workflow YAML.

## Deploy to Azure App Service (Linux custom container)

1. In Azure Portal, create a **Web App**.
2. Choose **Publish: Container**, **Operating System: Linux**, and a suitable App Service plan after checking current pricing and student credits.
3. Configure the container source as Docker Hub and image as:
   `YOUR_DOCKERHUB_USERNAME/kaleem-portfolio:latest`
4. If the Docker Hub repository is private, configure its registry credentials in the Web App's container settings. A public image avoids this step.
5. In the Web App → Configuration → Application settings, add:
   - `WEBSITES_PORT` = `8000`
6. Save and restart the Web App. Browse to the `https://YOUR_APP_NAME.azurewebsites.net` URL.
7. Check Log stream if startup fails. Confirm the container is listening on port 8000.

Azure pricing and portal labels can change. Check the current plan cost before creating resources. App Service and container registry charges may apply.

## Before publishing

- Review your email, LinkedIn and GitHub links.
- Confirm you are comfortable publishing the CV PDF and photograph publicly.
- Replace or remove any personal information you do not want public.
- Replace `SECRET_KEY` in `app/__init__.py` with a strong environment-based secret if you add sessions or forms.
- The contact page currently uses email/LinkedIn/GitHub links; it does not store or send form submissions.
- External Google Fonts require an internet connection; fallback fonts are provided by the browser.
- Project descriptions are based on the supplied CV. Add GitHub project links or screenshots only after confirming the repositories and demos are public.

## Routes

- `/` — portfolio home
- `/projects` — project details
- `/contact` — contact links
- `/health` — simple health check
