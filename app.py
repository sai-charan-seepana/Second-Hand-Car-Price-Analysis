
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from datetime import datetime

from data_processing import (
    load_and_clean_data,
    generate_data_summary
)

from statistical_analysis import (
    calculate_statistics,
    analyse_fuel_type,
    analyse_transmission,
    analyse_seller_type,
    analyse_ownership,
    correlation_analysis,
    top_resale_vehicles,
    generate_overall_summary,
    generate_findings
)

from visualizations import create_visualizations


st.set_page_config(
    page_title="Second-Hand Vehicle Analysis",
    page_icon="🚗",
    layout="wide"
)

CURRENT_YEAR = datetime.now().year


st.title("🚗 Second-Hand Vehicle Price Analysis")

st.markdown(
    """
    ### Vehicle Price Depreciation and Resale Analysis

    This application analyses second-hand vehicle data
    to understand the factors affecting resale prices
    and vehicle depreciation.
    """
)

st.divider()


st.sidebar.header("📂 Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload Vehicle CSV Dataset",
    type=["csv"]
)

try:

    if uploaded_file is not None:

        df = load_and_clean_data(uploaded_file)

        st.sidebar.success(
            "Uploaded dataset loaded successfully!"
        )

    else:

        df = load_and_clean_data()

        st.sidebar.info(
            "Using default car data.csv dataset"
        )

except Exception as e:

    st.error(
        f"Dataset loading failed: {e}"
    )

    st.stop()


st.sidebar.divider()

st.sidebar.header("🔍 Vehicle Filters")

fuel_options = sorted(
    df["Fuel_Type"].dropna().unique().tolist()
)

selected_fuel = st.sidebar.multiselect(
    "Select Fuel Type",
    options=fuel_options,
    default=fuel_options
)

transmission_options = sorted(
    df["Transmission"].dropna().unique().tolist()
)

selected_transmission = st.sidebar.multiselect(
    "Select Transmission",
    options=transmission_options,
    default=transmission_options
)

seller_options = sorted(
    df["Seller_Type"].dropna().unique().tolist()
)

selected_seller = st.sidebar.multiselect(
    "Select Seller Type",
    options=seller_options,
    default=seller_options
)

min_age = int(df["Age"].min())

max_age = int(df["Age"].max())

if min_age < max_age:

    selected_age = st.sidebar.slider(
        "Vehicle Age (Years)",
        min_value=min_age,
        max_value=max_age,
        value=(min_age, max_age)
    )

else:

    selected_age = (min_age, max_age)


filtered_df = df[

    (df["Fuel_Type"].isin(selected_fuel)) &

    (df["Transmission"].isin(selected_transmission)) &

    (df["Seller_Type"].isin(selected_seller)) &

    (df["Age"] >= selected_age[0]) &

    (df["Age"] <= selected_age[1])

].copy()


if filtered_df.empty:

    st.warning(
        "No vehicles found for the selected filters. "
        "Please change your filter selections."
    )

    st.stop()


st.header("📊 Overall Dashboard")

st.caption(
    "All prices are displayed in lakhs of Indian rupees."
)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Vehicles",
    f"{len(filtered_df):,}"
)

c2.metric(
    "Average Present Price",
    f"₹{filtered_df['Present_Price'].mean():.2f} L"
)

c3.metric(
    "Average Selling Price",
    f"₹{filtered_df['Selling_Price'].mean():.2f} L"
)

c4.metric(
    "Average Depreciation",
    f"{filtered_df['Depreciation_Percentage'].mean():.2f}%"
)

st.divider()


tab1, tab2, tab3, tab4, tab5 = st.tabs([

    "📊 Overview",

    "📈 Visualizations",

    "📉 Statistical Analysis",

    "💰 Resale Estimator",

    "📋 Dataset"

])


with tab1:

    st.header("Vehicle Analysis Overview")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Dataset Summary")

        summary = generate_overall_summary(
            filtered_df
        )

        st.dataframe(
            summary.rename("Value"),
            use_container_width=True
        )

    with col2:

        st.subheader("Important Findings")

        findings = generate_findings(
            filtered_df
        )

        for finding in findings:

            st.info(finding)

    st.divider()

    st.subheader("Top 10 Vehicles by Resale Percentage")

    best_cars = top_resale_vehicles(
        filtered_df
    )

    st.dataframe(
        best_cars,
        use_container_width=True,
        hide_index=True
    )


with tab2:

    st.header("📈 Graphical Analysis")

    st.write(
        "Explore different factors affecting "
        "second-hand vehicle prices."
    )

    figures = create_visualizations(
        filtered_df
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Vehicle Age vs Selling Price")

        fig = figures["Age vs Selling Price"]

        st.pyplot(fig)

        plt.close(fig)

    with col2:

        st.subheader("Kilometres vs Selling Price")

        fig = figures["Kilometres vs Selling Price"]

        st.pyplot(fig)

        plt.close(fig)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Fuel Type Comparison")

        fig = figures["Fuel Type Comparison"]

        st.pyplot(fig)

        plt.close(fig)

    with col2:

        st.subheader("Transmission Comparison")

        fig = figures["Transmission Comparison"]

        st.pyplot(fig)

        plt.close(fig)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Depreciation Distribution")

        fig = figures["Depreciation Distribution"]

        st.pyplot(fig)

        plt.close(fig)

    with col2:

        st.subheader("Vehicle Price Distribution")

        fig = figures["Price Distribution"]

        st.pyplot(fig)

        plt.close(fig)

    st.divider()

    st.subheader("Correlation Heatmap")

    fig = figures["Correlation Heatmap"]

    st.pyplot(fig)

    plt.close(fig)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Seller Type Comparison")

        fig = figures["Seller Type Comparison"]

        st.pyplot(fig)

        plt.close(fig)

    with col2:

        st.subheader("Top 10 Resale Vehicles")

        fig = figures["Top 10 Resale Vehicles"]

        st.pyplot(fig)

        plt.close(fig)


with tab3:

    st.header("📉 Statistical Analysis")

    st.subheader("Descriptive Statistics")

    statistics = calculate_statistics(
        filtered_df
    )

    st.dataframe(
        statistics,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Fuel Type Analysis")

    fuel_analysis = analyse_fuel_type(
        filtered_df
    )

    st.dataframe(
        fuel_analysis,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Transmission Analysis")

    transmission_analysis = analyse_transmission(
        filtered_df
    )

    st.dataframe(
        transmission_analysis,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Seller Type Analysis")

    seller_analysis = analyse_seller_type(
        filtered_df
    )

    st.dataframe(
        seller_analysis,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Previous Ownership Analysis")

    ownership_analysis = analyse_ownership(
        filtered_df
    )

    st.dataframe(
        ownership_analysis,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Correlation Analysis")

    correlation = correlation_analysis(
        filtered_df
    )

    st.dataframe(
        correlation,
        use_container_width=True
    )


with tab4:

    st.header("💰 Vehicle Resale Price Estimator")

    st.write(
        """
        Enter vehicle details to calculate an indicative
        resale price using a rule-based depreciation formula.
        """
    )

    col1, col2 = st.columns(2)

    with col1:

        present_price = st.number_input(

            "Reference Price (Lakhs)",

            min_value=0.1,

            max_value=1000.0,

            value=8.0,

            step=0.5

        )

        manufacturing_year = st.number_input(

            "Manufacturing Year",

            min_value=1900,

            max_value=CURRENT_YEAR,

            value=max(1900, CURRENT_YEAR - 5),

            step=1

        )

    with col2:

        km_driven = st.number_input(

            "Kilometres Driven",

            min_value=0,

            max_value=1000000,

            value=50000,

            step=1000

        )

        condition = st.selectbox(

            "Vehicle Condition",

            [
                "Excellent",
                "Good",
                "Average",
                "Poor"
            ]

        )

    st.caption(
        "The estimator uses assumed depreciation and condition "
        "factors. It is not a trained machine-learning model."
    )

    if st.button(
        "Calculate Resale Price",
        type="primary"
    ):

        age = CURRENT_YEAR - manufacturing_year

        condition_values = {

            "Excellent": 0.85,

            "Good": 0.75,

            "Average": 0.65,

            "Poor": 0.50

        }

        age_factor = (
            0.90 ** age
        )

        km_factor = max(

            0.70,

            1 - (km_driven / 200000) * 0.20

        )

        estimated_price = (

            present_price *

            age_factor *

            km_factor *

            condition_values[condition] / 0.75

        )

        estimated_price = max(
            0,
            estimated_price
        )

        depreciation = (

            (present_price - estimated_price) /

            present_price

        ) * 100

        st.success(
            f"Estimated Resale Price: ₹{estimated_price:.2f} Lakhs"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Vehicle Age",
            f"{age} Years"
        )

        col2.metric(
            "Estimated Price",
            f"₹{estimated_price:.2f} L"
        )

        col3.metric(
            "Estimated Depreciation",
            f"{depreciation:.2f}%"
        )


with tab5:

    st.header("📋 Vehicle Dataset")

    st.write(
        "View the processed vehicle records."
    )

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Download Processed Dataset")

    csv_file = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(

        label="Download Analysis as CSV",

        data=csv_file,

        file_name="vehicle_analysis.csv",

        mime="text/csv"

    )


st.divider()

st.header("📝 Project Conclusion")

st.write(
    """
    This project analyses second-hand vehicle prices using
    Python, Pandas, NumPy, Matplotlib, Seaborn and Streamlit.

    It helps users understand how vehicle age, kilometres
    driven, fuel type, transmission and ownership relate
    to resale prices and depreciation.

    The interactive dashboard provides statistical
    summaries, graphical analysis and an indicative
    resale price estimation tool.
    """
)

st.success(
    "Vehicle Price Analysis Completed Successfully!"
)

st.caption(
    "Second-Hand Vehicle Price Depreciation Analysis | "
    "Python and Streamlit Project"
)
