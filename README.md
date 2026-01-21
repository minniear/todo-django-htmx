# Todo Django HTMX

A simple Todo application built with Django and HTMX to demonstrate dynamic user interfaces without heavy JavaScript frameworks.

I'm using this as a learning project to get familiar with Django and HTMX integration. I intend on making more todo app clones with different frameworks to compare and contrast their approaches and ease of use.

## Features
- Add, complete, and delete todo items dynamically using HTMX.
    - Real-time updates without full page reloads.
- Separate lists for active and completed todos.
- Responsive design with Tailwind CSS.

## Installation
1. Clone the repository
2. Create a virtual environment and activate it
3. Install the required packages
   ```bash
   pip install -r requirements.txt
   ```
4. Apply migrations
   ```bash
    python manage.py migrate
    ```
5. Run the development server
    ```bash
    python manage.py runserver
    ```
6. Open your browser and navigate to `http://localhost:8000`

