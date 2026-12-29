# SpotifyPulse — End-to-End Streaming Analytics & ML Project

**[Open StreamSense on Streamlit ↗](https://streamsense9.streamlit.app/)** · [View on GitHub Pages](https://pragati6306.github.io/StreamSense-2/)

Filter 148,078 plays by year to explore listening patterns, top artists and tracks, and skip rates by platform. Both dashboards display historical model scores and do not run live predictions. [How the dashboard data is prepared](LIVE.md)

## Project Overview

**SpotifyPulse** is an end-to-end analytics project designed around a real-world Spotify streaming dataset. It combines exploratory analysis, product analytics, SQL, and machine learning to uncover user listening behavior, engagement patterns, and actionable product insights.

The project focuses on understanding how users interact with the platform, identifying factors influencing song skips and retention, and applying data-driven methods to support product and business decisions.

## Dataset

The dataset contains approximately **150,000 event-level Spotify streaming records**. Each event provides information about the track, listening session, playback behavior, platform, and user interaction.

### Available Features

* `spotify_track_uri`: Unique identifier associated with each track
* `ts`: Timestamp of the streaming event
* `platform`: Platform used for playback (Android, iOS, web player)
* `ms_played`: Playback duration in milliseconds
* `track_name`: Name of the streamed track
* `artist_name`: Artist associated with the track
* `album_name`: Album containing the track
* `reason_start`: Reason that initiated playback
* `reason_end`: Reason that ended playback
* `shuffle`: Indicates whether shuffle mode was enabled
* `skipped`: Indicates whether the track was skipped

## Project Structure

```text
StreamSense/
├── README.md
└── code_data_model/
    ├── dashboard.py
    ├── data/               # Raw and processed datasets (Git LFS)
    ├── models/             # Trained models (Git LFS)
    ├── notebooks/
    ├── scripts/
    ├── sql/
    └── requirements.txt
```

## Project Goals

### 1. Exploratory Data Analysis

The initial analysis focuses on understanding and preparing the streaming data.

* Clean and preprocess raw streaming records
* Convert timestamps and derive useful temporal features
* Examine listening behavior across time, platforms, and devices
* Analyze patterns in song-skipping behavior
* Calculate session-level listening metrics
* Identify the most-played tracks, artists, and albums

### 2. Product & Business Analytics

The project translates behavioral patterns into insights relevant to product decision-making.

* Determine peak listening periods
* Analyze platform usage and preferences
* Identify key factors associated with song skips
* Compare engagement across different platforms
* Study how session start and end reasons influence retention

### 3. Advanced Analytics & Machine Learning

Machine learning and behavioral analysis are used to understand and predict user activity.

* Build user listening sessions through sessionization
* Analyze retention and potential churn patterns
* Develop models for predicting song skips
* Cluster users and sessions based on behavioral characteristics
* Identify distinct user segments for targeted engagement strategies

### 4. SQL Analytics

SQL is used to perform event-level and session-level analysis efficiently.

* Calculate top tracks and artists based on playtime
* Analyze skip rates across platforms and time periods
* Compute average listening session durations
* Apply advanced SQL techniques including **CTEs** and **window functions**
* Perform sessionization and behavioral analysis directly through SQL

## Key Business Questions

SpotifyPulse is designed to answer questions such as:

1. **When are users most active on the platform?**
2. **Which platforms generate the strongest engagement?**
3. **What behavioral factors contribute to users skipping tracks?**
4. **Which insights can help improve user retention?**
5. **What distinct behavioral groups exist among users?**

## Technology Stack

### Data Analysis

* **Python**
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Plotly

### SQL & Data Querying

* PostgreSQL / SQLite
* CTEs
* Window Functions

### Machine Learning

* Scikit-learn
* Classification models for skip prediction
* Clustering algorithms for user/session segmentation

### Visualization

* Interactive dashboards
* Static analytical reports
* Executive-oriented visualizations

## Getting Started

### 1. Install dependencies

From the repository root, install the required Python packages:

```bash
pip install -r code_data_model/requirements.txt
```

### Run the dashboard locally

```bash
streamlit run code_data_model/dashboard.py
```

The dashboard expects the CSV files under `code_data_model/data/`. The CSV
files and trained models use Git LFS, but this workspace currently contains
only LFS pointer files for those assets. Restore the actual files and push
them before running or deploying the dashboard.

### 2. Perform exploratory analysis

Open and run:

```text
code_data_model/notebooks/01_eda.ipynb
```

This notebook contains the initial data cleaning, exploration, and behavioral analysis.

### 3. Run SQL analysis

Execute the queries available under:

```text
code_data_model/sql/
```

The directory contains basic analytics, advanced SQL queries, and sessionization logic.

### 4. Review product insights

Open:

```text
code_data_model/notebooks/02_business_insights.ipynb
```

to explore the business and product-oriented findings derived from the streaming data.

### 5. Run advanced analytics

Open:

```text
code_data_model/notebooks/03_advanced_analytics.ipynb
```

to examine skip prediction, clustering, and other advanced analytical techniques.

## Deploy the dashboard

[Deploy on Streamlit Community Cloud](https://share.streamlit.io/deploy?repository=pragati6306%2FStreamSense-2&branch=main&mainModule=streamlit_app.py) using branch `main` and entry point `streamlit_app.py`.
The app reads the same aggregated data as the GitHub Pages dashboard from
`docs/data.js`. It displays historical model scores and requires no CSV or pickle files.

To run this version locally, install the root dependencies with
`python -m pip install -r requirements.txt` and run `streamlit run streamlit_app.py`.

## Expected Outcomes

SpotifyPulse aims to deliver:

* A comprehensive view of Spotify user listening behavior
* Data-backed recommendations for improving product engagement
* Predictive models for understanding user interactions
* Behavioral segmentation to support targeted engagement strategies
* Executive-ready dashboards and analytical reports
