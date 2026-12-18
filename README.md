# GitHub Repository Analytics Dashboard

An interactive Python web application that allows users to explore,
analyse and manage GitHub repository data. It is designed for students
and developers interested in repository statistics and programming languages.

## Data Source

The dataset contains 100 public repositories retrieved from the
Python organisation using the GitHub REST API.

API endpoint: https://api.github.com/orgs/python/repos

The dataset includes repository names, programming languages,
stars, forks, open issues, creation dates and repository URLs.

## Features

- User registration and login using bcrypt password hashing
- SQLite database storage
- Repository search, sorting and filtering
- Interactive dashboard with statistics and charts
- Create, read, update and delete (CRUD) operations
- Object-oriented repository analytics
- AI assistant powered by Groq with conversation history
- Automated testing using pytest

## Technologies Used

- Python 3.13
- Streamlit
- pandas
- SQLite
- bcrypt
- requests
- GitHub REST API
- Groq API
- OpenAI Python library
- pytest
- Git and GitHub

## Installation and Running the Application

Clone the repository:

```bash
git clone https://github.com/Anshrith7997/CST1510_CW2.git
cd CST1510_CW2
```

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

Fetch the data:

```bash
python fetch_data.py
```

Create and populate the database:

```bash
python load_data.py
```

Start the application:

```bash
python -m streamlit run main.py
```

Open the local URL displayed in the terminal.

Register a new account and log in to access the Data, Dashboard,
Manage and Ask AI pages.

## AI Assistant Setup

Create a Groq API key at https://console.groq.com.

Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`
and replace the placeholder with your API key.

The real API key must never be uploaded to GitHub.

The other application pages work without an AI API key.

The AI assistant receives a summary of the repository dataset
and conversation history to answer questions about the data.

## Object-Oriented Programming

The `RepositoryAnalytics` class in `app_model/analytics.py`
encapsulates repository data analysis.

Its methods calculate:

- Total number of repositories
- Average values of numeric columns
- Highest values of numeric columns
- Average values grouped by category

The Dashboard page creates a `RepositoryAnalytics` object
using the filtered dataset and calls its methods to display
statistics and charts.

This separates analytical calculations from the user interface
and makes the code reusable and easier to test.

## Project Structure

| File or Folder | Description |
|---|---|
| `fetch_data.py` | Retrieves and cleans API data |
| `load_data.py` | Creates and populates the SQLite database |
| `main.py` | Login and registration page |
| `app_model/__init__.py` | Defines the Python package |
| `app_model/db.py` | Database connection |
| `app_model/schema.py` | Database table creation |
| `app_model/users.py` | User authentication and password hashing |
| `app_model/records.py` | Repository data and CRUD operations |
| `app_model/session.py` | Login session management |
| `app_model/analytics.py` | Object-oriented repository analytics |
| `app_model/ai.py` | AI integration and dataset summaries |
| `pages/1_Data.py` | Repository search, filtering and sorting |
| `pages/2_Dashboard.py` | Interactive statistics and charts |
| `pages/3_Manage.py` | Add, edit and delete records |
| `pages/4_Ask_AI.py` | AI chat interface |
| `DATA/raw.csv` | Repository dataset |
| `tests/test_project.py` | Automated test cases |
| `.streamlit/secrets.toml.example` | Example API key configuration |
| `requirements.txt` | Required Python libraries |
| `.gitignore` | Excludes private and unnecessary files |
| `README.md` | Project documentation |

## Testing

Run the automated tests using:

```bash
python -m pytest tests/ -v
```

All 13 automated tests passed during local testing.

The tests cover:

- User registration and login
- Incorrect password rejection
- Duplicate username prevention
- Password hashing
- Minimum password length validation
- Adding, updating and deleting records
- Repository search
- Invalid column name rejection
- AI dataset summaries
- AI request and response handling
- Missing API key handling
- RepositoryAnalytics class calculations

The tests use temporary databases and a fake AI client, so no
internet connection or API key is required.

## Security

- Passwords are hashed using bcrypt rather than stored as plain text.
- SQL placeholders protect user-supplied values against SQL injection.
- Column names are validated before being used in SQL queries.
- Protected pages require users to log in.
- Database files and real API keys are excluded from GitHub
  using `.gitignore`.

## Limitations

The AI assistant receives a dataset summary rather than the
complete database, which limits its ability to answer questions
about individual repositories.

The AI functionality also depends on internet connectivity,
API availability and provider rate limits.

## Future Improvements

- Add more repository data and advanced filtering options.
- Introduce role-based permissions for managing records.
- Add CSV export functionality.
- Improve AI analysis and dashboard visualisations.