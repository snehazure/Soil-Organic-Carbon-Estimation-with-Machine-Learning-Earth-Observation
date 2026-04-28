# Soil Organic Carbon Estimation with Machine Learning and Earth Observation

This repository contains a full workflow for estimating soil organic carbon (SOC) in western Germany from soil observations, climate reanalysis, terrain, and biomass data. The project starts from raw data downloads and ends with baseline and deep-learning experiments on a small SOC regression dataset.

## Project Summary

- Study area: western Germany
- Target: SOC at 0-5 cm depth
- Label set: 331 WoSIS samples collected between 2003 and 2013
- Main covariates: elevation, slope, aspect, temperature, precipitation, and above-ground biomass

The project compares classical machine learning and several deep-learning variants. With only a few hundred samples, the strongest models remain the simplest ones, which makes the repository useful as a reproducible benchmark for small-data geospatial regression.

## Data Sources

- WoSIS: soil organic carbon measurements from ISRIC / WoSIS
- ERA5: temperature and precipitation from the Copernicus Climate Data Store
- DEM: terrain information used to derive elevation, slope, and aspect
- ESA CCI biomass: above-ground biomass used as a covariate
- SoilGrids utilities: helper scripts for downloading and testing SoilGrids-derived features

Processed inputs are stored under `data/processed/`. Raw data are not meant to be committed to Git.

## Repository Layout

```
notebooks/                 Jupyter notebooks for the full workflow
data/
  raw/                     Downloaded source data
  processed/
    samples/               Final labeled SOC table
    covariates/            Feature tables and merged covariates
models/                    Saved model artifacts
results/                   Figures, CSV summaries, and exports
scripts/                   Helper scripts and utilities
requirements.txt           Python dependencies
```

## Notebooks

The workflow is organized as follows:

1. `01-download-wosis-western-germany.ipynb` - download and clean WoSIS soil observations
2. `02-add-era5.ipynb` - add climate features from ERA5
3. `03-extract-dem-features.ipynb` - extract terrain covariates from DEM data
4. `04-add-agb.ipynb` - add above-ground biomass
5. `05-baseline-models.ipynb` - random forest and other classical baselines
6. `06-simple-DL.ipynb` - simple PyTorch regression baseline
7. `07-foundation-model-transfer-learning.ipynb` - experimental CNN-style feature handling
8. `08-convlstm-spatiotemporal.ipynb` - spatiotemporal deep-learning experiment
9. `09-lstm-temporal.ipynb` - temporal sequence baseline
10. `10-ssl-masked-autoencoder.ipynb` - self-supervised masked autoencoder experiments

## Results at a Glance

- Random Forest is the strongest classical baseline.
- Simple deep-learning models are competitive but do not consistently beat the tree-based baseline.
- More complex spatiotemporal and self-supervised variants are exploratory and useful for comparing representation-learning ideas on small geospatial tabular data.

See the `results/` folder for generated figures, comparison tables, and exported artifacts when they are available locally.

## Setup

Requirements: Python 3.11 or newer.

```bash
git clone <your-github-repo-url>
cd soil-carbon-estimation
python -m venv soilcarb
soilcarb\Scripts\activate
pip install -r requirements.txt
```

## How to Run

If you already have the final processed dataset, start from the modeling notebooks:

```python
import pandas as pd
df = pd.read_csv('data/processed/samples/samples_western_germany_complete.csv')
```

Recommended run order:

1. Run notebooks 01-04 to rebuild the feature table from raw data.
2. Run notebooks 05-10 to reproduce the baseline and deep-learning experiments.
3. Inspect the outputs in `results/`.

## Dependencies

The project uses packages such as `pandas`, `xarray`, `rasterio`, `geopandas`, `scikit-learn`, `xgboost`, `torch`, `torchvision`, `torchgeo`, `matplotlib`, and `seaborn`. The full list is in `requirements.txt`.

## Notes

- Large raw datasets and environment folders are intentionally excluded from Git.
- Some notebooks depend on external data services, so they may require API access or manual downloads.
- The repository is most useful as a reproducible research workflow and a compact benchmark for SOC regression on small geospatial datasets.
