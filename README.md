# Emergency Communication Network for Rural Areas

A simulation and monitoring system for rural network implementations, featuring a Flask backend, SQLite database, and Bootstrap frontend.

## 📋 Prerequisites

Before you begin, ensure you have the following installed on your computer:
*   **Python 3.8** or higher: [Download Python](https://www.python.org/downloads/)
*   **Git** (optional, for cloning): [Download Git](https://git-scm.com/downloads)

## 🚀 Installation Instructions

Follow these steps to get the project running on your local machine (Windows, macOS, or Linux).

### 1. Get the Code
Download the project files or clone the repository:
```bash
git clone <repository-url>
cd kanka
```

### 2. Set Up a Virtual Environment
It is recommended to use a virtual environment to keep dependencies isolated.

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
Install the required software packages using `pip`:
```bash
pip install -r requirements.txt
```

### 4. Initialize the Database
The project includes a script to create the database and add sample data.
```bash
python add_sample_data.py
```
*You should see a message confirming that sample logs were added.*

## 🖥️ Running the Application

1.  Start the Flask server:
    ```bash
    python app.py
    ```
2.  Open your web browser and navigate to:
    ```
    http://127.0.0.1:5000
    ```

You should see the **Emergency Network Dashboard** with live logs and status cards.

## 🧪 Verification
To verify that everything is installed correctly, you can run the automated tests:
```bash
python test_app.py
```
*Expected output: `OK`*

## 📁 Project Structure
*   `app.py`: Main application code (Backend).
*   `database.db`: SQLite database file (created after running the app).
*   `templates/`: HTML files for the frontend.
*   `static/`: CSS and JavaScript files.
*   `requirements.txt`: List of Python libraries used.
