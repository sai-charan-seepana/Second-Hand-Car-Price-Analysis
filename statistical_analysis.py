
import pandas as pd
import numpy as np


def validate_data(df):
    required_columns = [
        "Car_Name",
        "Year",
        "Selling_Price",
        "Present_Price",
        "Kms_Driven",
        "Fuel_Type",
        "Seller_Type",
        "Transmission",
        "Owner",
        "Age",
        "Depreciation",
        "Depreciation_Percentage",
        "Resale_Percentage"
    ]

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            "Missing required columns: "
            + ", ".join(missing)
        )


def calculate_statistics(df):
    validate_data(df)

    numerical_columns = [
        "Selling_Price",
        "Present_Price",
        "Depreciation",
        "Depreciation_Percentage",
        "Resale_Percentage",
        "Age",
        "Kms_Driven"
    ]

    results = []

    for col in numerical_columns:
        series = df[col].dropna()
        mode_values = series.mode()

        mode = (
            mode_values.iloc[0]
            if not mode_values.empty
            else np.nan
        )

        results.append({
            "Variable": col,
            "Mean": series.mean(),
            "Median": series.median(),
            "Mode": mode,
            "Standard Deviation": series.std(),
            "Variance": series.var(),
            "Minimum": series.min(),
            "Maximum": series.max()
        })

    statistics_df = pd.DataFrame(results)

    return statistics_df.round(2)


def analyse_fuel_type(df):
    validate_data(df)

    fuel_analysis = df.groupby(
        "Fuel_Type"
    ).agg(
        Total_Vehicles=("Car_Name", "count"),
        Average_Selling_Price=("Selling_Price", "mean"),
        Average_Present_Price=("Present_Price", "mean"),
        Average_Depreciation=("Depreciation_Percentage", "mean"),
        Average_Resale_Percentage=("Resale_Percentage", "mean")
    ).reset_index()

    return fuel_analysis.round(2)


def analyse_transmission(df):
    validate_data(df)

    transmission_analysis = df.groupby(
        "Transmission"
    ).agg(
        Total_Vehicles=("Car_Name", "count"),
        Average_Selling_Price=("Selling_Price", "mean"),
        Average_Present_Price=("Present_Price", "mean"),
        Average_Depreciation=("Depreciation_Percentage", "mean"),
        Average_Resale_Percentage=("Resale_Percentage", "mean")
    ).reset_index()

    return transmission_analysis.round(2)


def analyse_seller_type(df):
    validate_data(df)

    seller_analysis = df.groupby(
        "Seller_Type"
    ).agg(
        Total_Vehicles=("Car_Name", "count"),
        Average_Selling_Price=("Selling_Price", "mean"),
        Average_Present_Price=("Present_Price", "mean"),
        Average_Depreciation=("Depreciation_Percentage", "mean")
    ).reset_index()

    return seller_analysis.round(2)


def analyse_ownership(df):
    validate_data(df)

    ownership_analysis = df.groupby(
        "Owner"
    ).agg(
        Total_Vehicles=("Car_Name", "count"),
        Average_Selling_Price=("Selling_Price", "mean"),
        Average_Depreciation=("Depreciation_Percentage", "mean"),
        Average_Resale_Percentage=("Resale_Percentage", "mean")
    ).reset_index()

    return ownership_analysis.round(2)


def correlation_analysis(df):
    validate_data(df)

    columns = [
        "Age",
        "Kms_Driven",
        "Present_Price",
        "Selling_Price",
        "Depreciation_Percentage",
        "Resale_Percentage"
    ]

    correlation = df[columns].corr(
        method="pearson"
    )

    return correlation.round(2)


def top_resale_vehicles(df):
    validate_data(df)

    top_cars = df.sort_values(
        by="Resale_Percentage",
        ascending=False
    ).head(10)

    result_columns = [
        "Car_Name",
        "Year",
        "Selling_Price",
        "Present_Price",
        "Kms_Driven",
        "Fuel_Type",
        "Transmission",
        "Resale_Percentage"
    ]

    return top_cars[
        result_columns
    ].reset_index(drop=True)


def generate_overall_summary(df):
    validate_data(df)

    summary = {
        "Total Vehicles": len(df),
        "Unique Car Models": df["Car_Name"].nunique(),
        "Average Selling Price": round(
            df["Selling_Price"].mean(), 2
        ),
        "Average Present Price": round(
            df["Present_Price"].mean(), 2
        ),
        "Average Depreciation Percentage": round(
            df["Depreciation_Percentage"].mean(), 2
        ),
        "Average Resale Percentage": round(
            df["Resale_Percentage"].mean(), 2
        ),
        "Average Vehicle Age": round(
            df["Age"].mean(), 2
        ),
        "Average Kilometres Driven": round(
            df["Kms_Driven"].mean(), 2
        )
    }

    return pd.Series(summary)


def generate_findings(df):
    validate_data(df)

    findings = []

    fuel = analyse_fuel_type(df)

    best_fuel = fuel.loc[
        fuel["Average_Selling_Price"].idxmax()
    ]

    findings.append(
        f"Fuel type with highest average selling "
        f"price: {best_fuel['Fuel_Type']}"
    )

    worst_fuel = fuel.loc[
        fuel["Average_Depreciation"].idxmax()
    ]

    findings.append(
        f"Fuel type with highest average "
        f"depreciation: {worst_fuel['Fuel_Type']}"
    )

    transmission = analyse_transmission(df)

    best_transmission = transmission.loc[
        transmission["Average_Selling_Price"].idxmax()
    ]

    findings.append(
        f"Transmission with highest average "
        f"selling price: {best_transmission['Transmission']}"
    )

    best_car = df.loc[
        df["Resale_Percentage"].idxmax()
    ]

    findings.append(
        f"Vehicle with highest resale percentage: "
        f"{best_car['Car_Name']}"
    )

    age_corr = df[
        ["Age", "Selling_Price"]
    ].corr().iloc[0, 1]

    findings.append(
        f"Correlation between vehicle age and "
        f"selling price: {age_corr:.2f}"
    )

    return findings


if __name__ == "__main__":
    from data_processing1 import load_and_clean_data

    df = load_and_clean_data()

    print("\n========== STATISTICAL ANALYSIS ==========")

    print("\n1. DESCRIPTIVE STATISTICS")
    print(
        calculate_statistics(df).to_string(index=False)
    )

    print("\n2. FUEL TYPE ANALYSIS")
    print(
        analyse_fuel_type(df).to_string(index=False)
    )

    print("\n3. TRANSMISSION ANALYSIS")
    print(
        analyse_transmission(df).to_string(index=False)
    )

    print("\n4. SELLER TYPE ANALYSIS")
    print(
        analyse_seller_type(df).to_string(index=False)
    )

    print("\n5. OWNERSHIP ANALYSIS")
    print(
        analyse_ownership(df).to_string(index=False)
    )

    print("\n6. CORRELATION ANALYSIS")
    print(correlation_analysis(df))

    print("\n7. TOP 10 RESALE VEHICLES")
    print(
        top_resale_vehicles(df).to_string(index=False)
    )

    print("\n8. OVERALL PROJECT SUMMARY")
    print(generate_overall_summary(df))

    print("\n9. AUTOMATIC FINDINGS")

    for finding in generate_findings(df):
        print("-", finding)

    print("\nSTATISTICAL ANALYSIS COMPLETED!")
