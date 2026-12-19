# Deploy MyLife OS 0.2 on PythonAnywhere

This guide uses a fresh PythonAnywhere web app and its own SQLite database. It does not change your Windows database or Version 0.1.

## 1. Get the code

Create or sign in to a free PythonAnywhere account. Open **Consoles → Bash**. Replace YOURUSERNAME with your PythonAnywhere username in the paths below.

    cd /home/YOURUSERNAME
    git clone --branch main https://github.com/hellosufyan01/mylifeos0.2.git mylifeos02
    cd /home/YOURUSERNAME/mylifeos02

These commands assume the repository is publicly cloneable and the destination does not already exist. If the repository is private, use PythonAnywhere's supported repository access or upload a source archive through Files. If the directory already exists, choose a new directory name to preserve its contents.

The WSGI entry point must be present in the downloaded code. The PythonAnywhere preparation adds wsgi.py and this guide locally. If these changes have not been published, use the direct app import shown in step 4, or upload wsgi.py through Files.

## 2. Create the virtual environment

Choose a Python version available in your Web tab. The example uses Python 3.11. Use the same version in both places.

    mkvirtualenv --python=/usr/bin/python3.11 mylifeos02-env
    pip install -r /home/YOURUSERNAME/mylifeos02/requirements.txt

If the command reports that the Python executable is missing, choose an installed version and recreate the environment with its matching executable under a new environment name.

## 3. Create the web app

Open **Web → Add a new web app**. Select your PythonAnywhere domain, then **Manual configuration**, and choose the matching Python version.

In the Web tab set the virtualenv path to

    /home/YOURUSERNAME/.virtualenvs/mylifeos02-env

## 4. Set the WSGI entry point

Open the WSGI configuration file linked from the Web tab. For the newly created web app, use the following code after replacing YOURUSERNAME.

    import sys

    project_path = "/home/YOURUSERNAME/mylifeos02"
    if project_path not in sys.path:
        sys.path.insert(0, project_path)

    from wsgi import application

If wsgi.py is not in your downloaded version, use this final line instead

    from app import app as application

Do not run python app.py as a persistent server in the Bash console. The Web tab starts the WSGI application.

## 5. Static files and database

Flask serves /static/ by default. Optionally add a Static Files mapping in the Web tab with URL /static/ and directory /home/YOURUSERNAME/mylifeos02/static.

The first import creates mylife_v02.db beside app.py. Keep the project in your home directory so the web app can write that file. Data remains in that file across reloads. The free plan has limited resources; SQLite is suitable for a small demonstration and can encounter contention with concurrent writes.

This app currently has no login. Use an empty demonstration database and avoid entering private information on a publicly accessible site.

Existing Windows records are not transferred automatically. Keep the original database and its backups. If you need to carry records over, use the app's backup download and restore on a new, empty deployment, after preserving any destination records. Uploading data to a hosted service is a separate decision.

## 6. Reload and verify

Click **Reload** on the Web tab. Open the domain displayed there. Visit /health and confirm the response identifies MyLife OS 0.2. Open each sidebar page, create a sample task, refresh, and check that it remains. Check the charts after adding sample records.

If the page fails, use the Web tab's error log. Common causes are a mismatched Python version, incorrect project path, missing dependencies, or a project directory that cannot be written. After changing the code or WSGI file, click Reload again.

## Updating later

Back up the database first. In the Bash console activate the environment with workon mylifeos02-env, update the project from Git, install requirements again if needed, and reload the web app. Keep database files outside version control.

Official references
- https://help.pythonanywhere.com/pages/Flask
- https://help.pythonanywhere.com/pages/StaticFiles
- https://help.pythonanywhere.com/pages/KindsOfDatabases

