# Soil Organic Carbon Prediction - Western Germany
project on predicting soil organic carbon 

## Overview

This project tests different ML approaches for predicting soil organic carbon (SOC) at 0-5cm depth in western Germany. The dataset is small (331 WoSIS samples from 2003-2013) with only 6 features: elevation, slope, aspect, temperature, precipitation, and above-ground biomass.

**Current results:**
- Random Forest: R² = 0.28 (baseline)
- Simple Deep Learning: R² = 0.23 (underperforms)
- Experimental CNN with pseudo-images: R² ≈ 0.29 (marginal improvement)

All models show limited performance due to small dataset and few features. 

**Study Area:** Western Germany, 331 soil samples, SOC range 3.4-450 g/kg (mean: 40 g/kg)

## Data Sources

**WoSIS (World Soil Information Service)**
- Downloaded from ISRIC REST API
- Filtered for western Germany, 2003-2013, 0-5cm depth
- 331 soil samples with measured SOC values

**ERA5 Climate Data**
- Temperature and precipitation from Copernicus Climate Data Store
- Downloaded manually from CDS website 
- Averaged ±1 year around sample date
- 0.25° resolution (~25km)

**SRTM Digital Elevation Model**
- 90m DEM from CGIAR-CSI, resampled to 30m
- Derived: elevation, slope, aspect

**ESA CCI Above-Ground Biomass**
- 2007 biomass data (closest year to samples)
- 1km resolution

## Setup

Requirements: Python 3.11+, 8GB RAM

```bash
git clone https://git.opendfki.de/ESA-Lab/thesis/soil-carbon-estimation.git
cd soil-carbon-estimation
python -m venv soilcarb
soilcarb\Scripts\activate  # Windows
pip install -r requirements.txt
```

**Note:** Raw data files (>500MB) are not in the repo. You can either:
1. Run notebooks 01-04
2. Use the included final dataset: `data/processed/samples/samples_western_germany_complete.csv`

## Notebooks

**Data pipeline (run in order):**

1. `01-download-wosis-western-germany.ipynb` - Download 331 WoSIS samples
2. `02-add-era5.ipynb` - Add temperature and precipitation 
3. `03-extract-dem-features.ipynb` - Extract elevation, slope, aspect from DEM
4. `04-add-agb.ipynb` - Add above-ground biomass → Final dataset (331 × 6 features)

**Modeling:**

5. `05-baseline-models.ipynb` - Random Forest and XGBoost baselines. RF gets R² = 0.28 (best so far). Includes soil metrics like RPD and RPIQ.

6. `06-torchgeo-semi-supervised.ipynb` - Simple 3-layer MLP using PyTorch. Gets R² = 0.23, underperforms RF. Shows deep learning needs more data.

7. `07-foundation-model-transfer-learning.ipynb` - Experimental CNN approach. Converts tabular features to "pseudo-images" to test CNN architectures. Gets R² ≈ 0.29, marginal improvement. Note: This is not real transfer learning since we don't have actual satellite imagery - it's just testing if CNN structure helps with tabular data.

## Project Structure

```
notebooks/          - Jupyter notebooks (01-07)
data/
  raw/              - WoSIS, ERA5, DEM, biomass (not in git)
  processed/samples/
    samples_western_germany_complete.csv  - Final dataset (331 × 6)
scripts/            - Utility scripts (mostly for SoilGrids)
models/             - Trained PyTorch models (not in git)
results/            - CSV results and figures
```

Main files:
- `samples_western_germany_complete.csv` - Final dataset
- `baseline_model_comparison.csv` - Model comparison results
- `requirements.txt` - Python dependencies

## Running the Code

**Quick start (use preprocessed data):**
```python
import pandas as pd
df = pd.read_csv('data/processed/samples/samples_western_germany_complete.csv')
```
Then run notebooks 05, 06, 07 for modeling.

**Full pipeline**
Run notebooks 01 → 02 → 03 → 04 → 05/06/07

## Key Findings

- Random Forest (R² = 0.28) is the best baseline
- Simple deep learning (R² = 0.23) underperforms with this small dataset
- Experimental CNN approach (R² ≈ 0.29) shows marginal improvement
- Main limitation: Only 331 samples × 6 features is not enough

## Requirements

Main packages (see `requirements.txt` for full list):
- pytorch, torchgeo, torchvision
- scikit-learn, xgboost
- xarray, rasterio, geopandas
- matplotlib, seaborn

Current status: Baseline models complete (Feb 2026)  
Next: Multi-modal learning with Sentinel-2 imagery
