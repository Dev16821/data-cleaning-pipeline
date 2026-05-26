import pandas as pd
import numpy as np
import random


def create_messy_engineering_dataset(file_path="engineering_messy_dataset.csv", rows=500):
    np.random.seed(42)
    random.seed(42)

    machine_types = [
        "Lathe", "lathe", " LATHE ",
        "CNC", "cnc", " Cnc ",
        "Drill", "drill", " DRILL ",
        "Milling", "milling", " MILLING "
    ]

    departments = [
        "Mechanical", "mechanical", " MECHANICAL ",
        "Mech", "mech", "M",
        "Electrical", "electrical", " ELECTRICAL ",
        "Elec", "elec", "E",
        "Civil", "civil", " CIVIL ",
        "C"
    ]

    maintenance_required = [
        "Yes", "yes", " YES ", "Y", "y",
        "No", "no", " NO ", "N", "n"
    ]

    machine_status = [
        "Working", "working", " WORKING ",
        "Idle", "idle", " IDLE ",
        "Failed", "failed", " FAILED ",
        "F", "W", "I"
    ]

    locations = [
        "Plant A", "plant a", " PLANT A ",
        "Plant B", "plant b", " PLANT B ",
        "Workshop", "workshop", " WORKSHOP ",
        "Lab", "lab", " LAB "
    ]

    data = {
        " Machine ID ": [f"MCH-{1000 + i}" for i in range(rows)],
        " Machine Type ": np.random.choice(machine_types, rows),
        " Department ": np.random.choice(departments, rows),
        " Operating Hours ": np.random.normal(1200, 300, rows).round(2),
        " Temperature C ": np.random.normal(75, 10, rows).round(2),
        " Vibration Level ": np.random.normal(4.5, 1.2, rows).round(2),
        " Power Consumption KW ": np.random.normal(35, 8, rows).round(2),
        " Maintenance Required ": np.random.choice(maintenance_required, rows),
        " Machine Status ": np.random.choice(machine_status, rows),
        " Location ": np.random.choice(locations, rows),
        " Failure Risk ": np.random.choice(
            ["Low", "low", " LOW ", "Medium", "medium", " MEDIUM ", "High", "high", " HIGH "],
            rows
        )
    }

    df = pd.DataFrame(data)

    # Add missing values randomly
    for col in df.columns:
        missing_indices = np.random.choice(df.index, size=int(rows * 0.04), replace=False)
        df.loc[missing_indices, col] = np.nan

    # Add numeric outliers
    outlier_indices = np.random.choice(df.index, size=10, replace=False)
    df.loc[outlier_indices, " Operating Hours "] = np.random.choice([8000, 10000, -500], size=10)

    outlier_indices = np.random.choice(df.index, size=10, replace=False)
    df.loc[outlier_indices, " Temperature C "] = np.random.choice([150, 200, -20], size=10)

    outlier_indices = np.random.choice(df.index, size=10, replace=False)
    df.loc[outlier_indices, " Vibration Level "] = np.random.choice([20, 25, -5], size=10)

    outlier_indices = np.random.choice(df.index, size=10, replace=False)
    df.loc[outlier_indices, " Power Consumption KW "] = np.random.choice([100, 150, -10], size=10)

    # Add duplicate rows
    duplicate_rows = df.sample(20, random_state=42)
    df = pd.concat([df, duplicate_rows], ignore_index=True)

    # Shuffle rows
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)

    df.to_csv(file_path, index=False)

    print(f"Messy engineering dataset created successfully: {file_path}")
    print(f"Shape: {df.shape}")
    print(f"Missing values: {df.isnull().sum().sum()}")
    print(f"Duplicate rows: {df.duplicated().sum()}")

    return df


if __name__ == "__main__":
    create_messy_engineering_dataset()