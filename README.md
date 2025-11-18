# Crime Data Analysis Project (2020–Nov 2025)

## 📘 Project Overview

This project is focused on analyzing crime data from 2020 through November 2025. The dataset is sourced from a Kaggle dataset by **utkarsh1093**, which includes detailed records of crime incidents, including spatial, temporal, victim, and weapon-related attributes. :contentReference[oaicite:0]{index=0}

The goal of this project is to:

- Perform exploratory data analysis (EDA) to understand crime trends over time (monthly/yearly), by location, crime type, and other factors.  
- Build predictive models to forecast crime rates or risk (e.g., crime volume by area or time).  
- Visualize crime hotspots (geospatial analysis).  
- Provide insights that could inform policy, public safety planning, or community awareness.

---

## 📂 Dataset Description

- **Source**: Kaggle — *Crime Data from 2020 to Nov 2025* by utkarsh1093. :contentReference[oaicite:1]{index=1}  
- **Coverage / Period**: January 2020 through November 2025.  
- **Geographic Scope**: Los Angeles Police Department (LAPD) crime data. :contentReference[oaicite:2]{index=2}  
- **Data Format**: CSV / tabular data.

### Key Columns (Attributes)

While the Kaggle listing does not provide a full schema in the README, typical columns based on similar LAPD crime datasets include:

| Column | Description |
|---|---|
| Date / Time | When the crime occurred. |
| Area / District | Geographical area or beat / police district. |
| Crime Code(s) | Numeric codes identifying crime types. |
| Crime Type / Description | Text description of the crime (e.g., “Assault”, “Burglary”). |
| Victim Age / Gender / Demographics | Information about the victim(s). |
| Weapon Used | Whether a weapon was used, and possibly type. |
| Premise Type | Where the crime occurred (street, residence, etc.). |
| Latitude / Longitude | Geospatial coordinates of the incident. |

**Note**: You should inspect the actual CSV file to confirm the exact columns and data types.

---

## 🔍 Getting Started

### Prerequisites

You’ll need:

- Python (recommended >= 3.8)  
- Key libraries: `pandas`, `numpy`, `matplotlib` / `seaborn`, `geopandas` (if doing spatial), `scikit-learn`, etc.  
- (Optional) Jupyter Notebook or Google Colab for interactive analysis.

### Installation

1. Clone this repository (or create your own).  
2. Download the dataset from Kaggle:

   - Sign in to Kaggle.  
   - Go to the dataset page: *Crime Data from 2020 to Nov 2025* by utkarsh1093. :contentReference[oaicite:3]{index=3}  
   - Download the CSV(s).  
   - Place the data file(s) in a folder like `data/`.

3. Install dependencies (example using pip):

   ```bash
   pip install pandas numpy matplotlib seaborn geopandas scikit-learn
