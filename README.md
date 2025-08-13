# Bitcoin Market Dashboard

Bitcoin Market Dashboard
This dashboard was developed to compare two key blockchain metrics: Trade Volume vs. Transaction Volume Ratio (TVTVR) and Bitcoin Days Destroyed (Cumulative) – BCDDC. The goal was to explore how trading activity and coin-holding behavior evolve over time, especially during major market movements. Using data retrieved from Nasdaq Data Link, I visualized these metrics in a clean and interactive layout, allowing users to observe correlations and detect possible shifts in market sentiment. The project demonstrates my ability to work with APIs, perform data transformation, and design dashboards that communicate financial insights effectively.
---

## Features

- **Data Retrieval from Nasdaq Data Link BCHAIN API**  
  Fetches historical daily data for:
  - **Bitcoin Trade Volume vs. Transaction Volume Ratio (TVTVR)**  
    Measures the ratio of trade volume to transaction volume, giving insight into market liquidity and trading behavior.
  - **Bitcoin Days Destroyed (Cumulative) – BCDDC**  
    Measures how much old bitcoin is being used over time. Older bitcoins spent contribute more to the total than recently moved coins, indicating long-term holder activity.

- **Flask Web Application**  
  Interactive dashboard served via Flask with clean routing and static assets.

- **Time Series Visualization**  
  Line charts plotting both metrics over time.

- **Metric Explanations**  
  Short, clear descriptions of each metric displayed above their respective graphs to aid interpretation.

- **Responsive Layout**  
  Built with HTML5 and CSS for mobile, tablet, and desktop devices.

---

## Tech Stack

- **Python** – Data handling and backend logic
- **Flask** – Web framework
- **Pandas** – Data manipulation
- **Matplotlib** – Chart generation
- **HTML5 / CSS3** – Frontend presentation
- **Nasdaq Data Link API** – Bitcoin and blockchain data source

---
