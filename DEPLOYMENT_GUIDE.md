# MIS453 Midterm - Step-by-Step Deployment Guide

This guide explains how to deploy your **AI Language Assistant** to the cloud using Hugging Face Spaces.

## 1. Preparation (GitHub)
Before deploying, make sure your code is on GitHub.

1.  Log in to [GitHub](https://github.com/).
2.  Create a **New Repository** named `mis453-midterm`.
3.  Open your terminal in the project folder and run:
    ```bash
    git init
    git add .
    git commit -m "Initial commit"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/mis453-midterm.git
    git push -u origin main
    ```

---

## 2. Deploying the Backend (API)
We will deploy the FastAPI backend using Docker on Hugging Face.

1.  Log in to [Hugging Face](https://huggingface.co/).
2.  Click **New Space** (Top right profile menu).
3.  **Space Name:** `language-assistant-backend`
4.  **License:** `MIT`
5.  **SDK:** Select **Docker**. (Choosing Docker is important!)
6.  **Create Space.**
7.  Once created, go to **Files** -> **Add file** -> **Upload files**.
8.  Upload these 3 files from your `backend` folder:
    *   `src/backend/Dockerfile` (The Dockerfile we created)
    *   `src/backend/requirements.txt`
    *   `src/backend/main.py`
    *   `src/backend/core.py`
    *(Tip: It's easier if you just connect your GitHub repo, but uploading manually works too).*

    **Better Method (Sync with GitHub):**
    *   Go to **Settings** in your Space.
    *   Scroll to **Docker Application**.
    *   Set **Dockerfile Path** to `backend/Dockerfile`.
    *   This is advanced. For now, **Manual Upload** of the files INSIDE `backend` to the **root** of the Space is the easiest way.
    
    **Manual Upload Checklist for Backend Space:**
    - [ ] `Dockerfile`
    - [ ] `requirements.txt`
    - [ ] `main.py`
    - [ ] `core.py`

9.  Wait for "Building". Once it says "Running", your API is live!
10. Note the **Space URL** (e.g., `https://huggingface.co/spaces/username/language-assistant-backend`). You will need this for the Frontend.

---

## 3. Deploying the Frontend (UI)
Now we deploy the Streamlit app.

1.  Click **New Space** again.
2.  **Space Name:** `language-assistant-frontend`
3.  **SDK:** Select **Streamlit**.
4.  **Create Space.**
5.  Go to **Files** -> **Add file** -> **Create a new file**.
6.  Name it `app.py`. Paste the content of your local `frontend/app.py`.
7.  **Important:** In `app.py`, find this line:
    ```python
    API_URL = "http://127.0.0.1:8000/process"
    ```
    Change it to your **Backend Space URL** from Step 2:
    ```python
    API_URL = "https://your-username-language-assistant-backend.hf.space/process"
    ```
8.  Create another file named `requirements.txt` and paste content from `frontend/requirements.txt`.
9.  The app will build and start running!

---

## 4. Submission
1.  Copy the links of both Spaces.
2.  Paste them into your Midterm Report Google Doc.
3.  Take screenshots of them running.

**Congratulations! Your AI app is now live on the internet! 🌍🚀**
