# Resume Search Flask

This project is a Flask application that allows users to upload PDF and DOC resumes, extract candidate information using spaCy, and make the data searchable via a Flask API without storing it in a database.

## Features

- Upload resumes in PDF and DOC formats.
- Extract candidate information such as name, email, phone, skills, education, and experience.
- Search for candidates based on name and skills.
- Lightweight and does not require a database for storage.

## Project Structure

```
resume-search-flask
├── src
│   ├── app.py                # Entry point of the Flask application
│   ├── config.py             # Configuration settings for the application
│   ├── api
│   │   ├── __init__.py       # Initializes the API module
│   │   └── routes.py         # Defines API endpoints for uploading and searching resumes
│   ├── services
│   │   ├── __init__.py       # Initializes the services module
│   │   ├── upload_service.py  # Handles file uploads
│   │   ├── parser_service.py  # Extracts text and parses candidate information
│   │   └── search_service.py  # Provides search functionality for candidates
│   ├── models
│   │   └── candidate.py       # Defines the Candidate data structure
│   ├── utils
│   │   ├── file_utils.py      # Utility functions for file operations
│   │   └── nlp_utils.py       # Utility functions for NLP processing with spaCy
│   └── tests
│       └── test_api.py        # Unit tests for API endpoints
├── requirements.txt            # Lists project dependencies
├── .env                        # Environment variables for the application
├── .gitignore                  # Files and directories to ignore by Git
└── README.md                   # Documentation for the project
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd resume-search-flask
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

4. Set up environment variables in the `.env` file as needed.

## Usage

1. Run the Flask application:
   ```
   python src/app.py
   ```

2. Use the API endpoints to upload resumes and search for candidates:
   - **Upload Resume**: `POST /api/upload`
   - **Search Candidates**: `GET /api/search?name=<name>&skills=<skills>`

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or features.

## License

This project is licensed under the MIT License.