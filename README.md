# Project: Easy-Maintenance

This project is a smart maintenance and production management system built as a web application. It aims to connect the maintenance, production, and warehouse departments in industrial settings to improve efficiency and reduce machine downtime.

This repository contains the Minimum Viable Product (MVP) which focuses on the core "Breakdown Management" workflow.

## Project Structure

The project is a monorepo containing two main parts:

- `/backend`: A Django / Django Rest Framework application that serves the REST API.
- `/frontend`: A React application that provides the user interface.

## Technology Stack

- **Backend:** Python, Django, Django Rest Framework
- **Frontend:** JavaScript, React.js
- **Database:** SQLite (for development), PostgreSQL (recommended for production)
- **API Authentication:** JSON Web Tokens (JWT)

## Setup and Running the Application

### Prerequisites

- Python 3.8+ and `pip`
- Node.js and `npm`

### 1. Backend Setup

1.  **Navigate to the backend directory:**
    ```bash
    cd backend
    ```

2.  **Install Python dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Apply database migrations:**
    This will set up the necessary database tables.
    ```bash
    python manage.py migrate
    ```

4.  **Seed the database with sample data (Optional):**
    This command creates sample users, machines, and breakdown reports for testing.
    ```bash
    python manage.py seed_data
    ```

5.  **Run the backend server:**
    The API server will start on `http://localhost:8000`.
    ```bash
    python manage.py runserver
    ```

### 2. Frontend Setup

1.  **Navigate to the frontend directory:**
    ```bash
    cd frontend
    ```

2.  **Install Node.js dependencies:**
    ```bash
    npm install
    ```

3.  **Run the frontend development server:**
    The React app will start on `http://localhost:3000`.
    ```bash
    npm start
    ```
    **Note:** Due to an environment issue encountered during development, `npm start` may be blocked. If this occurs, you can try running the script directly: `./node_modules/.bin/react-scripts start`

### 3. Test Users

The `seed_data` command creates the following users. The password for all users is `password123`.

- **Production Supervisor:** `prod_supervisor`
- **Maintenance Manager:** `maint_manager`
- **Maintenance Technician 1:** `tech1`
- **Maintenance Technician 2:** `tech2`

## API Endpoints

The core API endpoints are available under `/api/`.

- `/api/token/`: Obtain JWT token.
- `/api/token/refresh/`: Refresh JWT token.
- `/api/machines/`: List and manage machines.
- `/api/reports/`: List and manage breakdown reports.
