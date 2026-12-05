
import pandas as pd
import numpy as np
from datetime import datetime
import os

CURRENT_YEAR = datetime.now().year

REQUIRED_COLUMNS = [
    "Car_Name",
    "Year",
    "Selling_Price",
    "Present_Price",
    "Kms_Driven",
    "Fuel_Type",
    "Seller_Type",
    "Transmission",
    "Owner"
]


def load_and_clean_data(file=None):

    try:

        if file is not None:
            df = pd.read_csv(file)

        else:
            file_path = os.path.join(
                os.path.dirname(__file__),
                "car data.csv"
            )

            df = pd.read_csv("car data.csv")

        print("Dataset loaded successfully.")

    except FileNotFoundError:

        raise FileNotFoundError(
            "Dataset file not found. "
            "Please check the CSV file path."
        )

    except Exception as e:

        raise ValueError(
            f"Unable to load dataset: {e}"
        )

    df.columns = (
        df.columns
        .str.strip()
    )

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:

        raise ValueError(
            "Missing columns: "
            + ", ".join(missing_columns)
        )

    initial_records = len(df)

    df = df.drop_duplicates().copy()

    duplicates_removed = (
        initial_records - len(df)
    )

    print(
        "Duplicate records removed:",
        duplicates_removed
    )

    missing_before = df.isnull().sum()

    print("\nMissing values before cleaning:")
    print(missing_before)

    df = df.dropna(
        subset=REQUIRED_COLUMNS
    ).copy()

    numerical_columns = [
        "Year",
        "Selling_Price",
        "Present_Price",
        "Kms_Driven",
        "Owner"
    ]

    for col in numerical_columns:

        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    df = df.dropna(
        subset=numerical_columns
    ).copy()

    text_columns = [
        "Car_Name",
        "Fuel_Type",
        "Seller_Type",
        "Transmission"
    ]

    for col in text_columns:

        df[col] = (
            df[col]
            .astype(str)
            .str.strip()
        )

    for col in text_columns:

        df = df[
            df[col] != ""
        ].copy()

    df = df[
        (df["Year"] >= 1900) &
        (df["Year"] <= CURRENT_YEAR) &
        (df["Selling_Price"] > 0) &
        (df["Present_Price"] > 0) &
        (df["Kms_Driven"] >= 0) &
        (df["Owner"] >= 0)
    ].copy()

    df["Year"] = df["Year"].astype(int)

    df["Kms_Driven"] = (
        df["Kms_Driven"].astype(int)
    )

    df["Owner"] = df["Owner"].astype(int)

    df["Age"] = (
        CURRENT_YEAR - df["Year"]
    )

    df["Depreciation"] = (
        df["Present_Price"] -
        df["Selling_Price"]
    )

    df["Depreciation_Percentage"] = (
        df["Depreciation"] /
        df["Present_Price"]
    ) * 100

    df["Resale_Percentage"] = (
        df["Selling_Price"] /
        df["Present_Price"]
    ) * 100

    df["Annual_Depreciation"] = np.where(
        df["Age"] > 0,
        df["Depreciation"] / df["Age"],
        0
    )

    calculated_columns = [
        "Depreciation",
        "Depreciation_Percentage",
        "Resale_Percentage",
        "Annual_Depreciation"
    ]

    df[calculated_columns] = (
        df[calculated_columns].round(2)
    )

    df = df.reset_index(drop=True)

    print("\nDATA PREPROCESSING COMPLETED")
    print("------------------------------")

    print(
        "Total valid records:",
        len(df)
    )

    print(
        "Total columns:",
        len(df.columns)
    )

    print(
        "Missing values after cleaning:",
        df.isnull().sum().sum()
    )

    print(
        "Duplicate records remaining:",
        df.duplicated().sum()
    )

    print("\nFinal dataset:")
    print(df.head())

    return df


def generate_data_summary(df):

    summary = {

        "Total Vehicles": len(df),

        "Total Brands/Models":
            df["Car_Name"].nunique(),

        "Average Vehicle Age":
            round(df["Age"].mean(), 2),

        "Average Present Price":
            round(df["Present_Price"].mean(), 2),

        "Average Selling Price":
            round(df["Selling_Price"].mean(), 2),

        "Average Depreciation":
            round(
                df["Depreciation_Percentage"].mean(),
                2
            ),

        "Average Kilometres Driven":
            round(df["Kms_Driven"].mean(), 2)

    }

    return pd.Series(summary)


if __name__ == "__main__":

    df = load_and_clean_data()

    print("\nDATASET SUMMARY")

    print(
        generate_data_summary(df)
    )

    df.to_csv(
        "cleaned_car_data.csv",
        index=False
    )

    print(
        "\nCleaned dataset saved successfully."
    )
