# 🐾 Wildlife Explorer

## Project Overview

Wildlife Explorer is an interactive wildlife monitoring dashboard developed using Python and Streamlit.

The project explores wildlife populations, conservation statuses, and population trends to support wildlife conservation awareness.

## Main Features

1. Wildlife Dashboard
2. Animal Records
3. Population Analysis
4. Population Aggregation
5. Extinction Countdown
6. Conservation Status
7. Wildlife Prediction
8. User Login and Signup
9. About Project

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Scikit-learn
- SQLite
- Bcrypt

## Dataset

The current version uses a sample wildlife dataset containing animal species, population records, years, conservation statuses, habitats, and regions.

### Planned Data Source

The Living Planet Index Data Portal is the planned source for integrating publicly available wildlife population data in a future version of this project.

**Reference:** Living Planet Index Data Portal — Living Planet Database, managed by the Zoological Society of London (ZSL) and WWF.

## Installation

1. Install Python.
2. Create a virtual environment.
3. Install the required packages:

pip install -r requirements.txt

## Running the Project

Run the following command:

streamlit run app.py

## Database

SQLite is used to store user registration details. Bcrypt is used for password hashing.

## Project Purpose

The purpose of Wildlife Explorer is to explore wildlife population trends and promote awareness about endangered species and conservation.