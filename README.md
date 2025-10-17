# Selenium Automation Tests

This repository contains a suite of Selenium-based automation tests for a web application. The tests are written in Python using the `pytest` framework and `selenium` WebDriver.

## Features Tested

The test suite covers the following functionalities of the web application:

*   **User Authentication:**
    *   Sign Up
    *   Sign In
    *   Dashboard Access
    *   Logout
*   **To-Do List (CRUD Operations):**
    *   Create, Read, Update, Delete To-Do items.
*   **Travel Tracker (CRUD Operations):**
    *   Create, Read, Update, Delete Travel items.
*   **Finance Module:**
    *   Adding Income Entries.
*   **QuicDoc Module:**
    *   Navigation to Newshub and Prothom Alo.
*   **Learning Queue Module:**
    *   Adding Learning Items.

## Project Structure

The project is organized as follows:

```
selenium_automation/
├── conftest.py
├── test_add_income_entry.py
├── test_dashboard_access.py
├── test_learning_queue.py
├── test_logout.py
├── test_signin.py
├── test_signup.py
├── test_todo_crud.py
├── test_travel_tracker_crud.py
├── requirements.txt
└── .pytest_cache/
└── .venv/
└── .vscode/
```

*   `conftest.py`: Contains shared `pytest` fixtures (WebDriver initialization, base URL, user credentials) and helper functions (`_navigate_to`, `_login`) that are automatically discovered by `pytest`.
*   `test_*.py`: Each file contains test cases for a specific feature of the application.
*   `requirements.txt`: Lists the Python dependencies required to run the tests.
*   `.pytest_cache/`: Pytest cache directory.
*   `.venv/`: Python virtual environment.
*   `.vscode/`: VS Code configuration files.

## Requirements

To run these tests, you need:

*   **Python 3.x**
*   **Google Chrome browser** (or any other browser supported by Selenium WebDriver, with the corresponding WebDriver executable installed and accessible in your system's PATH).
*   **Web application running on `http://localhost:3000`** (or update `base_url` in `conftest.py`).

### Python Dependencies

Install the required Python packages using `pip`:

```bash
pip install -r requirements.txt
```

## How to Use

1.  **Clone the repository:**
    ```bash
    git clone [YOUR_REPOSITORY_URL]
    cd selenium_automation
    ```
2.  **Set up Python virtual environment (recommended):**
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    ```
3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Ensure Chrome WebDriver is installed:** Make sure you have the correct version of ChromeDriver installed and its path is configured in your system's PATH environment variable.
5.  **Start the web application:** Ensure your web application is running on `http://localhost:3000`.
6.  **Run all tests:**
    ```bash
    pytest
    ```
7.  **Run specific test file:**
    ```bash
    pytest test_finance.py
    ```
8.  **Run specific test function:**
    ```bash
    pytest test_finance.py::test_add_income_entry
    ```

---
**Note:** Some tests rely on specific XPaths that might be brittle if the UI changes. You may need to update the XPaths in the respective test files if tests start failing due to UI modifications.
