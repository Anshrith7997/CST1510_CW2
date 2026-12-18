# GitHub Repository Analytics Dashboard

An interactive Python web application that allows users to explore,
analyse and manage GitHub repository data. It is designed for students
and developers interested in repository statistics and programming languages.

## Live Application

The application is deployed on Streamlit Community Cloud.

Live URL: https://anshrith-gh-analytics.streamlit.app

GitHub repository: https://github.com/Anshrith7997/CST1510_CW2

Users can register a demonstration account and log in to access
the application.

The SQLite database is automatically initialised from the repository
dataset if the records table does not exist.

## Data Source

The dataset contains 100 public repositories retrieved from the
Python organisation using the GitHub REST API.

API endpoint: https://api.github.com/orgs/python/repos

The dataset includes repository IDs, repository names, programming
languages, stars, forks, open issues, creation dates and repository URLs.

## Features

- User registration and login using bcrypt password hashing
- SQLite database storage
- Automatic database initialisation
- Repository search, sorting and filtering
- Interactive dashboard with statistics and charts
- Create, read, update and delete (CRUD) operations
- Object-oriented repository analytics
- AI assistant powered by Groq with conversation history
- Automated testing using pytest
- Online deployment using Streamlit Community Cloud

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
- Streamlit Community Cloud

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

Note: Running load_data.py again replaces the repository records
with the contents of raw.csv.

Start the application:

```bash
python -m streamlit run main.py
```

Open the local URL displayed in the terminal.

Register a new account and log in to access the Data, Dashboard,
Manage and Ask AI pages.

The application can also initialise its records table automatically
using the existing DATA/raw.csv file when the database is created
for the first time.

## AI Assistant Setup

Create a Groq API key at https://console.groq.com.

Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`
and replace the placeholder with your API key.

The real API key must never be uploaded to GitHub.

For online deployment, API secrets are configured privately through
the Streamlit Community Cloud dashboard.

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
| `main.py` | Login, registration and database initialisation |
| `app_model/__init__.py` | Defines the Python package |
| `app_model/db.py` | Database connection |
| `app_model/schema.py` | Database table creation |
| `app_model/users.py` | User authentication and password hashing |
| `app_model/records.py` | Repository data, CRUD and initialisation |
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

An additional database initialisation check confirmed that
100 repository records were loaded automatically and that
a deleted record was not restored during subsequent initialisation.

The application was also deployed and manually tested using
Streamlit Community Cloud.

## Deployment

The application is hosted on Streamlit Community Cloud using
the main branch of the GitHub repository.

The application entry point is main.py, and dependencies are
defined in requirements.txt.

The database is automatically created and populated from raw.csv
when the records table does not exist.

## Security

- Passwords are hashed using bcrypt rather than stored as plain text.
- SQL placeholders protect user-supplied values against SQL injection.
- Column names are validated before being used in SQL queries.
- Protected pages require users to log in.
- Database files and real API keys are excluded from GitHub
  using .gitignore.
- Cloud API secrets are managed through Streamlit Community Cloud.

## Limitations

The AI assistant receives a dataset summary rather than the
complete database, which limits its ability to answer questions
about individual repositories.

The AI functionality also depends on internet connectivity,
API availability and provider rate limits.

SQLite database storage on Streamlit Community Cloud is not
guaranteed to be permanent.

Registered users share the repository dataset and can modify
its records. The deployed application is intended for educational
and demonstration purposes.

## Future Improvements

- Add more repository data and advanced filtering options.
- Introduce role-based permissions for managing records.
- Add CSV export functionality.
- Improve AI analysis and dashboard visualisations.
- Introduce persistent cloud database storage.