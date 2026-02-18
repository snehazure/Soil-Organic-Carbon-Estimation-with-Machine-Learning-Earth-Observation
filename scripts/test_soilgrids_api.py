"""
Test SoilGrids API - Single Sample

Quick test to diagnose API issues.
"""

import requests
import pandas as pd
from pathlib import Path

def test_soilgrids_api():
    """Test if SoilGrids API is working"""
    
    # Load one sample
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    input_file = project_root / "data/processed/samples/samples_western_germany_complete.csv"
    
    df = pd.read_csv(input_file)
    lat = df.iloc[0]['latitude']
    lon = df.iloc[0]['longitude']
    
    print(f"Testing SoilGrids API with sample location:")
    print(f"  Latitude: {lat}")
    print(f"  Longitude: {lon}\n")
    
    # Test API endpoint
    base_url = "https://rest.isric.org/soilgrids/v2.0/properties/query"
    
    params = {
        'lon': lon,
        'lat': lat,
        'property': 'clay',
        'depth': '0-5cm',
        'value': 'mean'
    }
    
    print("Sending request to SoilGrids...")
    try:
        response = requests.get(base_url, params=params, timeout=30)
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("✓ API is working!")
            print(f"\nResponse preview:")
            print(f"  Keys: {list(data.keys())}")
            
            if 'properties' in data and 'layers' in data['properties']:
                for layer in data['properties']['layers']:
                    if 'depths' in layer:
                        for depth_data in layer['depths']:
                            if 'values' in depth_data and 'mean' in depth_data['values']:
                                clay_value = depth_data['values']['mean']
                                print(f"  Clay content: {clay_value} g/kg")
                                return True
        else:
            print(f"✗ API Error: {response.status_code}")
            print(f"Response: {response.text[:500]}")
            return False
            
    except Exception as e:
        print(f"✗ Exception: {e}")
        return False

if __name__ == "__main__":
    success = test_soilgrids_api()
    
    if success:
        print("\n✓ API is working! The download script should work.")
        print("  If it's slow, consider using download_soilgrids_fast.py instead")
    else:
        print("\n✗ API is not responding. Options:")
        print("  1. Try again later (API may be down)")
        print("  2. Use pre-downloaded SoilGrids data")
        print("  3. Skip SoilGrids features for now")
