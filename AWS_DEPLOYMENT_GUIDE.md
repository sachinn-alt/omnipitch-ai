# AWS APP RUNNER DEPLOYMENT GUIDE — OMNIPITCH AI

This guide walks you through deploying OmniPitch AI to **AWS App Runner** in under 5 minutes to obtain a live public HTTPS URL.

---

## Option A: Direct Deployment via GitHub Repository (Recommended)

### Step 1: Push Code to GitHub
1. Create a new repository on GitHub named `omnipitch-ai`.
2. Push the codebase to GitHub:
   ```bash
   git init
   git add .
   git commit -m "Initial commit of OmniPitch AI"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/omnipitch-ai.git
   git push -u origin main
   ```

### Step 2: Create AWS App Runner Service
1. Sign in to the **AWS Management Console** and search for **App Runner**.
2. Click **Create Service**.
3. Under **Source**, select **Source code repository** and connect your GitHub account.
4. Select repository `omnipitch-ai` and branch `main`.
5. Under **Deployment triggers**, select **Automatic** (re-deploys automatically whenever you push code).

### Step 3: Configure Build Settings
* **Runtime:** `Python 3` (or **Dockerfile** if using container build)
* **Build Command:** `pip install -r backend/requirements.txt`
* **Start Command:** `cd backend && uvicorn main:app --host 0.0.0.0 --port 8000`
* **Port:** `8000`

### Step 4: Configure Environment Variables
Under **Environment Variables**, add:
* `OPENAI_API_KEY`: `your-sk-proj-openai-api-key-here`
* `LLM_MODEL`: `gpt-4o-mini`
* `PORT`: `8000`

### Step 5: Deploy & Get Public HTTPS URL
1. Click **Create & Deploy**.
2. AWS App Runner will build and launch your application.
3. Within 2–3 minutes, AWS will provide your live HTTPS Default Domain URL:
   `https://xxxxxx.us-east-1.awsapprunner.com`
4. Paste this HTTPS URL into your `CONCEPT_NOTE.md` and `PROJECT_REPORT.md` deliverables!

---

## Option B: Deployment via AWS ECR (Docker Image)

If you prefer building and pushing the Docker image directly:

```bash
# 1. Authenticate Docker to your AWS ECR Registry
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com

# 2. Create ECR repository
aws ecr create-repository --repository-name omnipitch-ai

# 3. Build and Tag Docker image
docker build -t omnipitch-ai .
docker tag omnipitch-ai:latest YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/omnipitch-ai:latest

# 4. Push Docker image to ECR
docker push YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/omnipitch-ai:latest
```

Then in **AWS App Runner**, select **Container registry -> Amazon ECR**, pick `omnipitch-ai:latest`, set Port `8000` and Environment Variables, and click **Deploy**.
