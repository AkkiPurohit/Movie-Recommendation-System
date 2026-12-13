# 🎬 Movie Recommendation System

A Streamlit-based movie recommendation app that helps users discover movies similar to a selected title. The application uses a precomputed similarity matrix and the OMDb API to display movie details and posters.

## Features

- Browse movies from the included dataset
- View movie poster, IMDb rating, year, genre, and plot
- Recommend five similar movies
- Display recommendation posters and details using OMDb

## Project Structure

```text
Movie-Recommendation-System/
├── app.py                 # Streamlit application (original code)
├── movie_dict.pkl         # Movie metadata used by the app
├── similarity.npy         # Precomputed similarity matrix
├── similarity.pkl         # Original serialized similarity artifact
├── requirements.txt       # Python dependencies
├── .gitignore             # Files excluded from Git
└── README.md              # Project documentation
```

## Requirements

- Python 3.8 or newer
- An internet connection for OMDb movie information and posters

## Setup and Run

1. Clone the repository:

   ```bash
   git clone <your-repository-url>
   cd Movie-Recommendation-System
   ```

2. Create and activate a virtual environment:

   **Windows**
   ```bash
   python -m venv .venv
   .venv\\Scripts\\activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

   Streamlit will provide a local URL (typically `http://localhost:8501`).

## Data and API

The recommendation data and precomputed similarity matrix are included in this repository. Movie information and posters are fetched from the [OMDb API](https://www.omdbapi.com/).

**API key note:** The original application contains an OMDb API key directly in `app.py`. The code has intentionally been preserved unchanged as requested. Before publishing this repository publicly, consider revoking/rotating that key and moving credentials to Streamlit secrets or environment variables.

## GitHub Publishing

```bash
git init
git add .
git commit -m "Initial commit: Movie Recommendation System"
git branch -M main
git remote add origin <your-repository-url>
git push -u origin main
```

## Notes

- The `.venv`, IDE settings, and Python cache files are excluded from this GitHub-ready package.
- The original application source file has not been modified.
