"""
Download SoilGrids Covariates for WoSIS Sample Locations

This script downloads additional soil covariates from SoilGrids v2.0 for our 331 WoSIS samples.
This will add 4 powerful predictors: clay content, pH, bulk density, and organic carbon density.

Date: 2026-02-17
Author: Sneha
"""

import pandas as pd
import numpy as np
import requests
import time
from pathlib import Path

def get_soilgrids_property(lat, lon, property_name, depth='0-5cm'):
    """
    Query SoilGrids REST API for a specific property at a location.
    
    Properties:
    - clay: Clay content (g/kg)
    - phh2o: pH in H2O
    - bdod: Bulk density (kg/dm³)
    - cec: Cation exchange capacity
    - nitrogen: Total nitrogen
    """
    
    base_url = "https://rest.isric.org/soilgrids/v2.0/properties/query"
    
    params = {
        'lon': lon,
        'lat': lat,
        'property': property_name,
        'depth': depth,
        'value': 'mean'  # Get mean prediction
    }
    
    try:
        response = requests.get(base_url, params=params, timeout=30)
        
        if response.status_code == 200:
            data = response.json()
            
            # Extract the mean value for the depth
            if 'properties' in data and 'layers' in data['properties']:
                for layer in data['properties']['layers']:
                    if 'depths' in layer:
                        for depth_data in layer['depths']:
                            if 'values' in depth_data and 'mean' in depth_data['values']:
                                return depth_data['values']['mean']
            return np.nan
        else:
            print(f"  Error {response.status_code} for {property_name} at ({lat}, {lon})")
            return np.nan
            
    except Exception as e:
        print(f"  Exception for {property_name} at ({lat}, {lon}): {str(e)}")
        return np.nan


def download_soilgrids_features(input_csv, output_csv):
    """
    Download SoilGrids features for all samples in the input CSV.
    """
    
    print("=" * 70)
    print("SOILGRIDS FEATURE DOWNLOAD")
    print("=" * 70)
    
    # Load existing data
    df = pd.read_csv(input_csv)
    print(f"\nLoaded {len(df)} samples from {input_csv}")
    
    # Properties to download (0-5cm depth to match SOC measurements)
    properties = {
        'clay': 'Clay content (g/kg)',
        'phh2o': 'pH in H2O',
        'bdod': 'Bulk density (kg/dm³)',
        'cec': 'Cation Exchange Capacity (mmol(c)/kg)'
    }
    
    # Initialize columns
    for prop in properties.keys():
        df[f'soilgrids_{prop}'] = np.nan
    
    # Download for each sample
    print(f"\nDownloading SoilGrids data for {len(df)} locations...")
    print("This will take ~10-15 minutes (rate limit: 1 request/second)")
    print("-" * 70)
    
    for idx, row in df.iterrows():
        if (idx + 1) % 10 == 0:
            print(f"Progress: {idx+1}/{len(df)} ({(idx+1)/len(df)*100:.1f}%)")
        
        lat = row['latitude']
        lon = row['longitude']
        
        # Download each property
        for prop_code, prop_name in properties.items():
            value = get_soilgrids_property(lat, lon, prop_code, depth='0-5cm')
            df.loc[idx, f'soilgrids_{prop_code}'] = value
            
            # Respect rate limit (max 1 request/second)
            time.sleep(1.1)
    
    print(f"\nCompleted: {idx+1}/{len(df)} samples")
    
    # Convert units if needed
    # bdod is in cg/cm³, convert to g/cm³
    df['soilgrids_bdod'] = df['soilgrids_bdod'] / 100
    
    # Check missing values
    print("\n" + "=" * 70)
    print("DOWNLOAD SUMMARY")
    print("=" * 70)
    for prop_code, prop_name in properties.items():
        col_name = f'soilgrids_{prop_code}'
        missing = df[col_name].isna().sum()
        available = len(df) - missing
        print(f"{prop_name:40s}: {available:3d}/{len(df)} available ({missing} missing)")
        if available > 0:
            print(f"  Range: {df[col_name].min():.2f} - {df[col_name].max():.2f}")
    
    # Save to CSV
    df.to_csv(output_csv, index=False)
    print(f"\n✓ Saved enhanced dataset to: {output_csv}")
    print(f"  Total features: {len(df.columns)}")
    print(f"  New features added: {len(properties)}")
    
    return df


if __name__ == "__main__":
    # Paths (relative to project root)
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    
    input_file = project_root / "data/processed/samples/samples_western_germany_complete.csv"
    output_file = project_root / "data/processed/samples/samples_western_germany_with_soilgrids.csv"
    
    # Create output directory if needed
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    # Download features
    df_enhanced = download_soilgrids_features(input_file, output_file)
    
    print("\n" + "=" * 70)
    print("DONE! Next steps:")
    print("  1. Run notebook 09 to retrain models with new features")
    print("  2. Expected improvement: R² = 0.28 → 0.35-0.40")
    print("=" * 70)
