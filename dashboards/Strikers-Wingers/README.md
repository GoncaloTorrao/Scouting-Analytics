# Carlos Forbs Analytical Dashboard

## Author
**Gonçalo Torrão**  
Email: goncalo.torrao30@gmail.com  
Date: 2025-11-11  

---

## Overview
This interactive dashboard provides a detailed analytical overview of Carlos Forbs, a right winger currently playing for Club Brugge in the Jupiler Pro League. It presents season statistics, per-90 metrics, offensive contributions, efficiency compared to expected goals/assists, and multiple visualizations including bar charts, radar charts, and video highlights.  

The dashboard is designed for scouts, analysts, and football enthusiasts who want a quick and interactive way to explore the player’s performance.

---

## Table of Contents
1. [Data Requirements](#data-requirements)  
2. [Installation](#installation)  
3. [Running the Dashboard](#running-the-dashboard)  
4. [Dashboard Sections](#dashboard-sections)  
5. [Contact](#contact)  

---



---

## Data Requirements
The dashboard relies on a CSV file with season statistics located at:

```bash
data/Strikers-Wingers/CarlosForbs/CarlosForbsSeasonStats.csv
```
---

## Installation

### Requirements
- Python 3.8 or higher  
- Streamlit  
- Pandas  
- Plotly  

Install dependencies with:

```bash
pip install streamlit pandas plotly
```

## Running the Dashboard

- Open a terminal and navigate to the dashboard folder:
```bash
cd dashboards/Strikers-Wingers/CarlosForbs
```
- Run the dashboard:
```bash
streamlit run CarlosForbsDashboard.py
```
- The dashboard will open in your default web browser.

## Dashboard Sections
1. Player Profile

Displays the player’s personal and football-related information.

2. Highlights

Embedded YouTube video showing the player’s highlights for the 2023/2024 season.

3. Key Performance Indicators (Per 90)

Goals/90: Goals scored per 90 minutes

Assists/90: Assists per 90 minutes

xG/90: Expected goals per 90 minutes

xA/90: Expected assists per 90 minutes

Progressive Carries/90, Progressive Passes/90, Progressive passes received/90: Measures contribution in build-up play

4. Offensive Profile (Bar Chart)

Horizontal bar chart showing attacking contributions per 90 minutes:

- Goals/90

- Assists/90

- Progressive Carries/90

- Progressive Passes/90

5. Efficiency vs Expected

Shows how efficient the player is compared to expected statistics:

- Goals vs xG: Goals scored as a percentage of xG

- Assists vs xAG: Assists as a percentage of xAG

6. Radar Chart

Visualizes attacking contributions in a single radar chart per 90 minutes:

- Goals/90

- Assists/90

- Progressive Carries/90

- Progressive Passes/90

- Progressive passes received/90

7. Summary

Summary highlighting the player’s key season metrics, contributions in build-up play, and overall offensive profile.

Contact

For questions, suggestions, or collaboration opportunities, contact:
Gonçalo Torrão – goncalo.torrao30@gmail.com