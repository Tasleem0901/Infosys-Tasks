# Weekend Project

## Project Structure
```
weekend_project/
├── data/
│   ├── raw/              <- Original datasets
│   └── processed/        <- Cleaned/processed datasets
├── notebooks/            <- Jupyter notebooks
├── src/                  <- Source Python scripts
│   ├── data_processing.py
│   └── utils.py
├── streamlit_app.py      <- Streamlit dashboard
├── requirements.txt      <- Python dependencies
└── README.md             <- Documentation
```

## Setup Instructions
1. Clone this project or unzip the provided folder.
2. Navigate into the folder and create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the Streamlit app:
   ```bash
   streamlit run streamlit_app.py
   ```

## Sample Data
We included `sample_data.csv` and `sample_data.json` in `data/raw/` to test the dashboard quickly.
