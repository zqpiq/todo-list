# Django Todo List

A simple todo list application built with Django for managing daily tasks with tags.

## Features

- Create, update, delete tasks
- Tag system for task organization
- Mark tasks as complete/incomplete
- Optional deadlines for tasks
- Clean, responsive interface

## Requirements

- Python 3.8+
- Django 4.0+

## Quick Start

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run migrations**
   ```bash
   python manage.py migrate
   ```

3. **Start server**
   ```bash
   python manage.py runserver
   ```

4. **Access application**
   - Home: `http://127.0.0.1:8000/`
   - Tags: `http://127.0.0.1:8000/tags/`

## Models

- **Task**: content, created date, optional deadline, completion status, tags
- **Tag**: name for categorizing tasks

## Pages

- **Home (`/`)**: Todo list with all tasks, sorted by status and date
- **Tags (`/tags/`)**: Manage tags for task organization
