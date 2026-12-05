import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


sns.set_theme(
    style="whitegrid",
    palette="deep"
)

REQUIRED_COLUMNS = [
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


def validate_data(df):

    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing:

        raise ValueError(
            "Missing required columns: "
            + ", ".join(missing)
        )

    if df.empty:

        raise ValueError(
            "Dataset is empty. Cannot create graphs."
        )


def age_vs_selling_price(df):

    fig, ax = plt.subplots(figsize=(9, 5))

    sns.scatterplot(
        data=df,
        x="Age",
        y="Selling_Price",
        hue="Fuel_Type",
        alpha=0.7,
        ax=ax
    )

    ax.set_title(
        "Vehicle Age vs Selling Price",
        fontsize=14
    )

    ax.set_xlabel("Vehicle Age (Years)")
    ax.set_ylabel("Selling Price (Lakhs)")

    ax.legend(title="Fuel Type")

    plt.tight_layout()

    return fig

def kilometres_vs_price(df):

    fig, ax = plt.subplots(figsize=(9, 5))

    sns.scatterplot(
        data=df,
        x="Kms_Driven",
        y="Selling_Price",
        hue="Transmission",
        alpha=0.7,
        ax=ax
    )

    ax.set_title(
        "Kilometres Driven vs Selling Price",
        fontsize=14
    )

    ax.set_xlabel("Kilometres Driven")
    ax.set_ylabel("Selling Price (Lakhs)")

    ax.legend(title="Transmission")

    plt.tight_layout()

    return fig

def fuel_type_comparison(df):

    fuel_data = df.groupby(
        "Fuel_Type"
    )["Selling_Price"].mean().reset_index()

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.barplot(
        data=fuel_data,
        x="Fuel_Type",
        y="Selling_Price",
        hue="Fuel_Type",
        legend=False,
        ax=ax
    )

    ax.set_title(
        "Average Selling Price by Fuel Type",
        fontsize=14
    )

    ax.set_xlabel("Fuel Type")
    ax.set_ylabel("Average Selling Price (Lakhs)")

    plt.tight_layout()

    return fig

def transmission_comparison(df):

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.boxplot(
        data=df,
        x="Transmission",
        y="Selling_Price",
        hue="Transmission",
        legend=False,
        ax=ax
    )

    ax.set_title(
        "Selling Price by Transmission Type",
        fontsize=14
    )

    ax.set_xlabel("Transmission Type")
    ax.set_ylabel("Selling Price (Lakhs)")

    plt.tight_layout()

    return fig

def depreciation_distribution(df):

    fig, ax = plt.subplots(figsize=(9, 5))

    sns.histplot(
        data=df,
        x="Depreciation_Percentage",
        bins=20,
        kde=True,
        ax=ax
    )

    ax.set_title(
        "Distribution of Vehicle Depreciation",
        fontsize=14
    )

    ax.set_xlabel("Depreciation Percentage")
    ax.set_ylabel("Number of Vehicles")

    plt.tight_layout()

    return fig

def price_distribution(df):

    fig, ax = plt.subplots(figsize=(9, 5))

    sns.histplot(
        data=df,
        x="Selling_Price",
        bins=20,
        kde=True,
        ax=ax
    )

    ax.set_title(
        "Distribution of Second-Hand Vehicle Prices",
        fontsize=14
    )

    ax.set_xlabel("Selling Price (Lakhs)")
    ax.set_ylabel("Number of Vehicles")

    plt.tight_layout()

    return fig

def correlation_heatmap(df):

    numerical_columns = [
        "Age",
        "Kms_Driven",
        "Present_Price",
        "Selling_Price",
        "Depreciation",
        "Depreciation_Percentage",
        "Resale_Percentage",
        "Owner"
    ]

    correlation = df[
        numerical_columns
    ].corr()

    fig, ax = plt.subplots(figsize=(11, 7))

    sns.heatmap(
        correlation,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        linewidths=0.5,
        ax=ax
    )

    ax.set_title(
        "Correlation Between Vehicle Attributes",
        fontsize=14
    )

    plt.tight_layout()

    return fig

def seller_type_comparison(df):

    seller_data = df.groupby(
        "Seller_Type"
    )["Selling_Price"].mean().reset_index()

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.barplot(
        data=seller_data,
        x="Seller_Type",
        y="Selling_Price",
        hue="Seller_Type",
        legend=False,
        ax=ax
    )

    ax.set_title(
        "Average Selling Price by Seller Type",
        fontsize=14
    )

    ax.set_xlabel("Seller Type")
    ax.set_ylabel("Average Selling Price (Lakhs)")

    plt.tight_layout()

    return fig

def top_resale_vehicles_chart(df):

    top_cars = df.nlargest(
        10,
        "Resale_Percentage"
    ).copy()


    top_cars["Vehicle"] = (
        top_cars["Car_Name"].astype(str)
        + " ("
        + top_cars["Year"].astype(str)
        + ")"
    )

    top_cars = top_cars.sort_values(
        "Resale_Percentage",
        ascending=True
    )

    fig, ax = plt.subplots(figsize=(10, 6))

    sns.barplot(
        data=top_cars,
        x="Resale_Percentage",
        y="Vehicle",
        hue="Vehicle",
        legend=False,
        ax=ax
    )

    ax.set_title(
        "Top 10 Vehicles by Resale Percentage",
        fontsize=14
    )

    ax.set_xlabel("Resale Percentage")
    ax.set_ylabel("Vehicle")

    plt.tight_layout()

    return fig

def create_visualizations(df):

    validate_data(df)

    figures = {

        "Age vs Selling Price":
            age_vs_selling_price(df),

        "Kilometres vs Selling Price":
            kilometres_vs_price(df),

        "Fuel Type Comparison":
            fuel_type_comparison(df),

        "Transmission Comparison":
            transmission_comparison(df),

        "Depreciation Distribution":
            depreciation_distribution(df),

        "Price Distribution":
            price_distribution(df),

        "Correlation Heatmap":
            correlation_heatmap(df),

        "Seller Type Comparison":
            seller_type_comparison(df),

        "Top 10 Resale Vehicles":
            top_resale_vehicles_chart(df)

    }

    return figures

if __name__ == "__main__":

    from data_processing import load_and_clean_data


    df = load_and_clean_data()

    figures = create_visualizations(df)

    print("\nVISUALIZATION ANALYSIS")

    print("------------------------------")

    for title, figure in figures.items():

        print("Generated:", title)

        figure.savefig(
            title.lower()
            .replace(" ", "_")
            .replace("&", "and")
            + ".png",
            dpi=300,
            bbox_inches="tight"
        )

    print("\nAll 9 graphs generated successfully.")

    plt.show()
    plt.close("all")