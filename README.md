
# Workout Log Project

## Description
A Python application to record and track daily workouts.

## Features
- Add workout details
- Validate exercise duration
- Validate calories burned
- Save records in CSV format
- Display workout history in a readable table
- Handle file errors safely
- Handle keyboard interruptions

## Project Structure

- main.py - Main application
- workout.py - Workout input and validation
- storage.py - CSV storage and display
- requirements.txt - Dependencies
- .gitignore - Ignored files

## Technologies
- Python
- CSV
- Git
- GitHub

## How to Run

```bash
python main.py
```

## Git Assignment

### 1. Assignment Branch

Created the assignment branch using:

```bash
git switch -c workout-assignment
```

### 2. Incorrect Staging and Unstaging

Created a temporary file named temporary-note.txt.

Staged the wrong file:

```bash
git add temporary-note.txt
```

Unstaged it using:

```bash
git restore --staged temporary-note.txt
```

Result:
The file was removed from the staging area but remained in the working directory.

### 3. Commit Revert

A demonstration commit was created and reverted using:

```bash
git revert HEAD
```

This created a new commit that reverses the previous commit without deleting Git history.

### 4. Commit History

Record the actual revert commit hash and terminal output here after completing the Git revert operation.

### 5. GitHub

The project is maintained on the workout-assignment branch.
