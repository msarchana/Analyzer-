# InsightAI — Intelligent Text Analytics & Context Understanding

A Streamlit student-project upgrade of the original Smart AI Text Analyzer. It retains the existing pretrained models:
- Sentiment: `cardiffnlp/twitter-roberta-base-sentiment-latest`
- Topic classification: `facebook/bart-large-mnli` (zero-shot)

## Features
1. Responsive custom dark UI, branded header, logo-style identity and new project name.
2. Login, registration, password hashing, logout, disabled-account checks.
3. Dedicated administrator sign-in, admin dashboard with live user/analysis/sentiment metrics and charts, recent analyses, user management, and cross-user analysis history. The last active administrator cannot be demoted.
4. Sentiment, topic confidence chart, keyword extraction, text statistics and context notes.
5. CSV batch analysis (up to 100 rows per batch), CSV exports and individual PDF report.
6. Per-user analysis history, search, deletion and export.
7. SQLite persistence for users, analysis records and audit events.
8. Audit logs for sign-in, analysis, account changes and errors; Python operational log at `logs/app.log`.
9. Model/system information page for administrators.

## Requirements
- Windows 10/11
- Python 3.10 or 3.11 recommended
- 8 GB RAM recommended; CPU inference works but may be slow
- Internet connection on first AI model use
- Several GB of free disk space recommended for pretrained model downloads

## Run on Windows using VS Code
The Python project files are inside the `InsightAI` folder. If you opened the outer repository folder (`InsightAI_Upgraded_Project`) in VS Code, first change into the app folder in the terminal:
```powershell
Set-Location .\InsightAI
```
If VS Code is already opened directly on the `InsightAI` folder, skip that command. Confirm the terminal is in the folder containing `app.py` and `requirements.txt`:
```powershell
Get-Location
Get-ChildItem app.py, requirements.txt
```

1. Check Python:
   ```powershell
   py --version
   ```
2. Create a virtual environment if `.venv` does not already exist:
   ```powershell
   py -3.11 -m venv .venv
   ```
   If that command fails but Python is installed, try `py -m venv .venv`.
3. Install packages using the project's interpreter (activation is optional):
   ```powershell
   .\.venv\Scripts\python.exe -m pip install --upgrade pip
   .\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
   ```
   If you prefer to activate the environment, run:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation, either use the project's interpreter commands above or activate from Command Prompt with `.venv\Scripts\activate.bat`.
   PyTorch/Transformers downloads can take time.
4. Start the application from this same `InsightAI` folder:
   ```powershell
   .\.venv\Scripts\python.exe -m streamlit run .\app.py
   ```
5. Open the local address shown in the terminal, usually `http://localhost:8501`.
6. Create your account from **Create account**. Public registration always creates a normal user. To grant the first admin account, follow the bootstrap instructions below; admins can then use **Admin sign in**.

## Create the first administrator (local project setup)
For safer defaults, public registration never creates an admin. The existing **Admin sign in** uses the account in this project's `insightai.db`; it does not use separate environment-variable credentials. Do not copy/import `insightai_admin.py` from the optional standalone Admin Module ZIP: that add-on uses a separate `insightai_admin.db` and is not connected to this application's login or analysis history. There is no `setup_admin.py` script.

Create a user account first, stop Streamlit, then run these commands from the `InsightAI` folder (the folder containing `database.py`):
```powershell
.\.venv\Scripts\python.exe -c "import database as d; u=d.get_user_by_login('YOUR_USERNAME'); print('User not found' if not u else 'User ID: '+str(u['id']))"
```
Copy the user ID shown. Then run:
```powershell
.\.venv\Scripts\python.exe -c "import database as d; print('Role updated' if d.set_user_role(USER_ID, 'admin') else 'User not found or role unchanged')"
```
Replace `YOUR_USERNAME` with your account name, and `USER_ID` with the numeric ID printed by the first command (for example, `2`); do not type the angle brackets. Restart Streamlit, choose **Admin sign in**, and sign in with that account. The **Admin dashboard**, **User management**, and cross-user **Analysis history** are restricted to active admin accounts. Once the first admin is set up, admins can promote or demote other accounts from **User management**. The last active administrator is protected from demotion. This setup is intended for a local academic demonstration; protect the database file and do not expose the admin bootstrap to public users.

## Important files
- `app.py`: UI, navigation, page logic and actions.
- `auth.py`: password hashing, registration and login.
- `database.py`: SQLite schema, queries, history and audit logs.
- `analyzer.py`: model loading, inference and keyword extraction.
- `reports.py`: PDF report generator.
- `config.py`: project title and model configuration.
- `assets/style.css`: reserved for optional external styles; main theme is embedded in `app.py`.
- `logs/app.log`: operational errors and diagnostic events.
- `insightai.db`: created automatically on first launch.

## Testing checklist
- Create account; verify duplicate username/email is rejected.
- Sign in with correct and incorrect credentials.
- Analyze positive, negative and neutral example text.
- Confirm topic chart, keywords, word/character counts, and PDF download.
- Upload sample CSV and export batch results.
- Confirm history only shows the signed-in user's records.
- Promote a test account to admin; test user management and audit logs.
- Disable a user, then confirm that user cannot continue using the app.
- Delete an analysis and confirm it disappears from history.
- Check `logs/app.log` after intentionally causing an error.

## Limitations / responsible use
- The models are pretrained inference models; this project does not train them from scratch.
- RoBERTa was originally designed for social-media text; results can be wrong for sarcasm, local languages, long documents or domain-specific wording.
- BART topic scores are relative model scores, not calibrated probabilities.
- Keyword extraction is a frequency-based baseline, not a dedicated semantic keyword model.
- SQLite is suitable for a local prototype, not a high-traffic multi-user deployment.
- This is a student prototype. Before public deployment, add HTTPS, CSRF/session hardening appropriate to deployment, rate limiting, secret management, backups, privacy policy and security review.
