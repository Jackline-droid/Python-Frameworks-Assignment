# CORD-19 Research Papers Analysis App

This project is a **Streamlit web app** that provides a basic analysis of COVID-19 research papers using a sample of the **CORD-19 dataset**. Users can explore trends, top journals, and search for specific papers interactively.

---

## Features

- **Filter papers by year range** using a slider  
- **Search by journal name**  
- **Search by keyword** in title or abstract  
- **View filtered papers** in a scrollable table  
- **Visualize trends** with bar charts for papers per year and top journals  

---

## Dataset

- We use a **sample of the CORD-19 metadata** (`metadata_sample.csv`) for faster processing.  
- Original dataset can be downloaded from [Kaggle CORD-19 Challenge](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge).

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Frameworks_Assignment.git
cd Frameworks_Assignment

---

## Create and Activate a virtual environment

# Windows CMD
python -m venv myenv
myenv\Scripts\activate.bat

# Or PowerShell
myenv\Scripts\Activate.ps1

## Install required packages
pip install pandas matplotlib seaborn streamlit

## Running the App
streamlit run app.py
