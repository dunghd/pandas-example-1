# verify_setup.py

import pandas as pd
import numpy as np

def main():
    """
    Runs a series of tests to verify that the Pandas and NumPy installation is working.
    """
    print("--- Verifying Pandas and NumPy Setup ---")
    
    # --- 1. Version Check ---
    print(f"Pandas version: {pd.__version__}")
    print(f"NumPy version: {np.__version__}")
    print("-" * 35)

    # --- 2. DataFrame Creation ---
    print("Step 1: Creating a sample DataFrame...")
    data = {
        'City': ['Ho Chi Minh City', 'Hanoi', 'Da Nang', 'Hanoi', 'Ho Chi Minh City'],
        'Temperature': [33, 35, 29, 36, 34],
        'Rainfall_mm': [150, 120, 200, 110, np.nan],  # Include a missing value
        'Category': ['A', 'B', 'A', 'B', 'A']
    }
    df = pd.DataFrame(data)
    print("DataFrame created successfully:")
    print(df.head())
    print("-" * 35)

    # --- 3. Data Inspection ---
    print("Step 2: Inspecting DataFrame info...")
    # .info() gives a technical summary of the DataFrame
    df.info()
    print("-" * 35)
    
    # --- 4. Basic Analysis & Filtering ---
    print("Step 3: Performing basic analysis...")
    
    # Calculate the average temperature
    avg_temp = df['Temperature'].mean()
    print(f"\nAverage temperature: {avg_temp:.2f}°C")
    
    # Filter for cities with temperature > 33°C
    hot_cities = df[df['Temperature'] > 33]
    print("\nCities with temperature above 33°C:")
    print(hot_cities)
    print("-" * 35)

    # --- 5. Handling Missing Data ---
    print("Step 4: Handling missing data...")
    # Fill the missing rainfall value with the mean
    mean_rainfall = df['Rainfall_mm'].mean()
    df_filled = df.fillna({'Rainfall_mm': mean_rainfall})
    print("DataFrame after filling missing rainfall:")
    print(df_filled)
    print("-" * 35)

    # --- 6. GroupBy Aggregation ---
    print("Step 5: Performing a GroupBy aggregation...")
    # Calculate the average temperature for each category
    avg_temp_by_category = df.groupby('Category')['Temperature'].mean()
    print("Average temperature by category:")
    print(avg_temp_by_category)
    print("-" * 35)
    
    print("✅ --- Verification Successful! Your Pandas environment is working correctly. ---")


if __name__ == "__main__":
    main()