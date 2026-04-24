# Huawei Group Revenue Data Analysis

## Project Overview

This project is based on Huawei's official annual reports (2014-2023), using Python
to systematically analyze Huawei Group's revenue performance over a decade. It
visualizes revenue trends, business segment changes, and R&D investment through
line charts.

---

## Data Source

- Huawei Official Annual Reports (2014 - 2023)
- Unit: 100 Million RMB

---

## Analysis Dimensions

| Dimension                     | Description                                              |
|-------------------------------|----------------------------------------------------------|
| Total Revenue Trend           | Ten-year revenue change line chart                       |
| Three Business Segments       | Carrier / Enterprise / Consumer Business comparison      |
| Revenue vs Profit Comparison  | Total Revenue vs Net Profit vs R&D Expenditure           |
| R&D Ratio                     | R&D expenditure as a percentage of total revenue         |

---

## Key Findings

- Huawei's total revenue grew from **288.2 Billion RMB** in 2014 to a peak of
  **858.8 Billion RMB** in 2019
- Starting in 2019, US sanctions caused a significant decline in Consumer Business
  revenue
- Revenue fell to **636.8 Billion RMB** in 2021, the lowest point in recent years
- In 2023, with the launch of the Mate60 series, revenue recovered to
  **704.2 Billion RMB**
- R&D investment continued to increase, reaching **23.4%** of total revenue in 2023

---

## Technologies Used

- Python 3.x
- pandas
- matplotlib

---

## How to Run

```bash
# Install dependencies
pip install pandas matplotlib

# Run the analysis
python src/analysis.py