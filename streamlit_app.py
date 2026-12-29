"""Streamlit Community Cloud dashboard using the same aggregates as GitHub Pages."""
import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="StreamSense | Listening history", layout="wide")
source = Path(__file__).parent / "docs" / "data.js"
report = json.loads(source.read_text(encoding="utf-8").split("=", 1)[1].strip().rstrip(";"))
green = "#13aa75"

st.title("StreamSense")
st.caption("Spotify listening history · July 2013 – December 2024 · One listener")
period = st.selectbox("Listening period", ["All years", *sorted((k for k in report if k.isdigit()), reverse=True)])
data = report[period]
for col, (label, value) in zip(st.columns(5), [
    ("Plays", f"{data['plays']:,}"), ("Hours", f"{data['hours']:,.1f}"),
    ("Tracks", f"{data['tracks']:,}"), ("Artists", f"{data['artists']:,}"),
    ("Skip rate", f"{data['skips']/data['plays']:.1%}"),
]):
    col.metric(label, value)


def counts(key, label):
    frame = pd.DataFrame(data[key], columns=[label, "Plays", "Skips"])
    frame["Skip rate (%)"] = (100 * frame.Skips / frame.Plays).round(2)
    return frame


def plot(fig):
    fig.update_traces(marker_color=green)
    fig.update_layout(margin=dict(t=15, b=10), height=320)
    st.plotly_chart(fig, use_container_width=True)


patterns, content, skip, models = st.tabs(["Listening patterns", "Top music", "Skip analysis", "Model results"])
hourly = counts("hourly", "Hour")
platform = counts("platforms", "Platform")
with patterns:
    monthly = counts("months", "Month")
    monthly["Month"] = pd.to_datetime(monthly.Month, format="%Y-%m")
    monthly = monthly.set_index("Month").asfreq("MS", fill_value=0).reset_index()
    peak = monthly.loc[monthly.Plays.idxmax()]
    st.subheader("Monthly plays")
    st.caption(f"Peak month · {peak.Month:%B %Y} with {peak.Plays:,} plays")
    plot(px.area(monthly, x="Month", y="Plays", color_discrete_sequence=[green]))
    left, right = st.columns(2)
    with left:
        st.subheader("Plays by hour")
        plot(px.bar(hourly, x="Hour", y="Plays"))
    with right:
        st.subheader("Plays by platform")
        plot(px.bar(platform, x="Platform", y="Plays"))
with content:
    st.subheader("Most played artists")
    artists = pd.DataFrame(data["artistTop"], columns=["Artist", "Plays"])
    plot(px.bar(artists.iloc[::-1], x="Plays", y="Artist", orientation="h"))
    st.subheader("Most played tracks")
    st.dataframe(pd.DataFrame(data["trackTop"], columns=["Track", "Artist", "Plays"]),
                 hide_index=True, use_container_width=True)
with skip:
    st.subheader("Skip rate by hour")
    plot(px.bar(hourly, x="Hour", y="Skip rate (%)", hover_data=["Plays", "Skips"]))
    st.subheader("Platform breakdown")
    st.dataframe(platform, hide_index=True, use_container_width=True)
    st.download_button("Download platform CSV", platform.to_csv(index=False),
                       file_name=f"platforms-{period}.csv", mime="text/csv")
with models:
    st.subheader("Skip prediction")
    st.caption("Historical scores from the original dashboard. These are fixed across years. This app does not run predictions.")
    st.dataframe(pd.DataFrame({
        "Model": ["Gradient Boosting", "Random Forest", "Logistic Regression"],
        "AUC": [0.970, 0.964, 0.954], "Accuracy": ["89.7%", "88.3%", "87.2%"],
    }), hide_index=True, use_container_width=True)
st.divider()
st.caption("[Maven Analytics](https://mavenanalytics.io/data-playground/spotify-streaming-history) · [Source and preprocessing](https://github.com/pragati6306/StreamSense-2) · Times follow the source dataset.")
