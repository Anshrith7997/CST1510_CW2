# GitHub Repository Analytics Dashboard

An interactive Python web application that allows users to explore,
analyse and manage GitHub repository data. It is designed for students
and developers interested in repository statistics and programming languages.

## Data Source

The dataset contains 100 public repositories retrieved from the
Python organisation using the GitHub REST API.

https://api.github.com/orgs/python/repos

## Features

- User registration and login using bcrypt password hashing
- SQLite database storage
- Repository search, sorting and filtering
- Interactive dashboard with statistics and charts
- Create, read, update and delete operations
- AI assistant powered by Groq
- Automated testing using pytest

## Technologies Used

- Python 3.13
- Streamlit
- pandas
- SQLite
- bcrypt
- GitHub REST API
- Groq API
- pytest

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

## AI Assistant Setup

Create a Groq API key at https://console.groq.com.

Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`
and replace the placeholder with your API key.

The real API key must never be uploaded to GitHub.

The other application pages work without an AI API key.

## Project Structure

| File or Folder | Description |
|---|---|
| fetch_data.py | Retrieves and cleans API data |
| load_data.py | Loads data into SQLite |
| main.py | Login and registration page |
| app_model/ | Database, authentication, records, sessions and AI |
| pages/ | Data, Dashboard, Manage and Ask AI pages |
| DATA/raw.csv | Repository dataset |
| tests/ | Automated test cases |
| requirements.txt | Required Python libraries |
| .gitignore | Excludes private and unnecessary files |

## Testing

Run the automated tests using:

```bash
python -m pytest tests/ -v
```

All 12 automated tests passed during local testing.

The tests use temporary databases and a fake AI client, so no
internet connection or API key is required.

## Security

Passwords are hashed using bcrypt and SQL placeholders are used
to protect input values against SQL injection.

The database and API key are excluded from GitHub using .gitignore.