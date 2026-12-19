# MyLife OS 0.2

For hosting on PythonAnywhere, see [PythonAnywhere deployment guide](PYTHONANYWHERE.md).

A local, single-person life management application built with Flask, SQLite and Flask-SQLAlchemy. This folder is independent of Version 0.1. It contains no Git remote and uses its own database, mylife_v02.db.

## Start on Windows

Double-click Start_MyLife_OS.bat. The first run creates .venv and installs the requirements. The browser opens when the server is ready. Keep the terminal open while using the app. Press Ctrl+C to stop it. Running the batch file again opens the existing server.

Python 3 and the Windows py launcher are required. If setup fails, read the terminal message. For missing dependencies, check your internet connection and run the batch file again.

## Pages

The sidebar opens Dashboard, Habits, Tasks, Finances, Goals, Analytics, Fitness, Nutrition, Study, Sleep, Mood & Journal, Daily Routine and Settings. Use Add record to enter information, Edit to update it, and Delete to remove it after confirmation. Search and date filters narrow the record lists. Habit history allows checking in for a chosen date.

Finances has separate expense, income and budget sections. Amounts use Indian rupees. Charts use the locally bundled Chart.js library. Empty charts indicate no saved records for that period.

## Phone access

The default startup opens the app on the laptop. To enable phone access, stop the running app and double-click Start_MyLife_OS_Phone.bat. On Android, open http://LAPTOP-IP:5052 using the laptop's Wi-Fi IPv4 address. Both devices must be on the same network. This app has no login, so use only a trusted private network.

## Data and backups

Records are saved in mylife_v02.db in this folder. Settings offers SQLite backup download, restore and JSON export. Restore replaces the current records and first saves a copy in backups. Keep backups private. Database files, backups, .env and .venv are excluded from Git.

The schema version is stored in the database. Startup creates missing tables and applies the included additive migration. Back up before updating the application.

## Development and tests

From PowerShell in this folder:

    py -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe -m unittest discover -s tests

Tests use a temporary database. See TEST_REPORT.md for results.

## Publish to a new repository

Create a new empty repository on GitHub after reviewing this project. In this folder, initialize Git with git init, then add the source files and commit them. Add the NEW repository URL as origin and push your branch. Never use the Version 0.1 repository as the destination.

    git init
    git add .
    git commit -m "Add MyLife OS 0.2"
    git branch -M main
    git remote add origin YOUR_NEW_REPOSITORY_URL
    git push -u origin main

## Project files

app.py contains the database models, validation and pages. launcher.py opens the browser after startup. templates contains the page layouts. static contains the interface and charts. tests contains automated checks.

