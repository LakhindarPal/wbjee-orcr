import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

df = pd.read_csv("wbjee_counselling_data.csv")
model = joblib.load("wbjee_cr_model.pkl")

st.title("WBJEE Counselling Rank Predictor 2025")


def with_all(values):
    return ["All"] + sorted(values)


institute_list = with_all(df["Institute"].unique())
program_list = with_all(df["Program"].unique())
stream_list = with_all(df["Stream"].unique())
quota_list = with_all(df["Quota"].unique())
category_list = with_all(df["Category"].unique())
round_list = with_all(df["Round"].unique())

institute = st.selectbox("Institute", institute_list)
program = st.selectbox("Program", program_list)
stream = st.selectbox("Stream", stream_list)
quota = st.selectbox("Quota", quota_list)
category = st.selectbox("Category", category_list)
round_number = st.selectbox("Round", round_list)

year = 2025

subset = df.copy()
if institute != "All":
    subset = subset[subset["Institute"] == institute]
if program != "All":
    subset = subset[subset["Program"] == program]
if stream != "All":
    subset = subset[subset["Stream"] == stream]
if quota != "All":
    subset = subset[subset["Quota"] == quota]
if category != "All":
    subset = subset[subset["Category"] == category]
if round_number != "All":
    subset = subset[subset["Round"] == round_number]

if len(subset) > 0:
    opening_rank = subset["Opening Rank"].mean()
    input_df = pd.DataFrame(
        [
            {
                "Institute": institute if institute != "All" else "Aggregate",
                "Program": program if program != "All" else "Aggregate",
                "Stream": stream if stream != "All" else "Aggregate",
                "Quota": quota if quota != "All" else "Aggregate",
                "Category": category if category != "All" else "Aggregate",
                "Round": round_number if round_number != "All" else -1,
                "Opening Rank": opening_rank,
                "Year": year,
            }
        ]
    )

    predicted_rank = model.predict(input_df)[0]
    st.info(f"Estimated Opening Rank: {int(round(opening_rank))}")
    st.success(f"Predicted Closing Rank: {int(round(predicted_rank))}")

    history_subset = subset.sort_values(by="Year")
    plt.figure(figsize=(8, 4))
    plt.plot(
        history_subset["Year"],
        history_subset["Opening Rank"],
        linestyle="-",
        marker="o",
        label="Opening Rank",
    )
    plt.plot(
        history_subset["Year"],
        history_subset["Closing Rank"],
        linestyle="--",
        marker="o",
        label="Closing Rank",
    )
    plt.axhline(
        y=predicted_rank, color="red", linestyle=":", label="Predicted Closing Rank"
    )
    chart_title = f"{program if program != 'All' else 'All Programs'} at {institute if institute != 'All' else 'All Institutes'}"
    plt.title(chart_title)
    plt.xlabel("Year")
    plt.ylabel("Rank")
    plt.gca().invert_yaxis()
    plt.grid(True, linestyle="--", alpha=0.7)
    plt.legend()
    st.pyplot(plt)
else:
    st.warning(
        "⚠️ Prediction unavailable: No historical data for this combination. The program/stream may not be offered or seats might be filled."
    )
