# ProfileCard Generator

A beginner-friendly profile card generator built with **Python Flask**, **HTML**, **CSS**, **JavaScript**, and **Jinja2**. The form sends the user's details to Flask using a **POST request**. Flask validates the values and Jinja2 displays the generated profile card.

No database is needed. Submitted information is displayed in the response and is not permanently stored.

## Project structure

```text
ProfileCard_Generator/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Requirements

- Windows 10/11
- Python 3.9 or newer
- Visual Studio Code (recommended)

## Setup on Windows

### 1. Extract and open the project

Download and extract `ProfileCard_Generator.zip`. In VS Code, choose **File → Open Folder** and select the extracted `ProfileCard_Generator` folder.

### 2. Open the VS Code terminal

Choose **Terminal → New Terminal**. Confirm that the terminal is inside the project folder.

### 3. Create a virtual environment

```powershell
py -m venv .venv
```

A virtual environment keeps this project's Python packages separate from other projects.

### 4. Activate the virtual environment

For the VS Code PowerShell terminal:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this command in the current terminal, then try activation again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

You should see `(.venv)` at the beginning of the terminal prompt after activation.

If you are using Command Prompt instead of PowerShell, activate with:

```bat
.venv\Scripts\activate.bat
```

### 5. Install the required package

```powershell
py -m pip install -r requirements.txt
```

### 6. Start the Flask application

```powershell
py app.py
```

Keep this terminal open while using the website. Flask will show a local address, usually `http://127.0.0.1:5000`.

### 7. Open the website

Open your browser and visit:

```text
http://127.0.0.1:5000
```

### 8. Test the application

1. Enter a name.
2. Enter a short bio.
3. Optionally paste a direct image URL.
4. Click **Generate profile card**.
5. Confirm that the card displays your name, bio, and image.
6. Try leaving the image URL blank. Your name's initial should appear.
7. Try a broken image URL. The initial avatar should appear as a fallback.
8. Try submitting without a name or bio to see the validation message.

To stop the Flask server, click the terminal and press `Ctrl + C`.

## How it works

1. The browser submits the form to `/` using the HTTP `POST` method.
2. Flask reads the submitted values using `request.form`.
3. The backend checks required fields, length limits, and the image URL format.
4. Flask passes the validated profile data to `index.html` using `render_template`.
5. Jinja2 inserts the profile name, bio, image URL, and initial into the page.
6. JavaScript detects an image that fails to load and displays the initial avatar instead.

## Validation notes

- Name is required and limited to 60 characters.
- Bio is required and limited to 300 characters.
- Image URL is optional. If supplied, it must be an absolute HTTP or HTTPS URL.
- A URL can have valid syntax but still fail to load an image. The frontend handles that case with the initial avatar.

## Upload to GitHub

After testing the project:

```powershell
git init
git add .
git commit -m "Create Profile Card Generator"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/ProfileCard_Generator.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. Create an empty repository on GitHub named `ProfileCard_Generator` before running the remote and push commands. If Git asks you to sign in, follow the authentication prompt.

---

**Internship task:** Task 2 – User Profile Card Generator
