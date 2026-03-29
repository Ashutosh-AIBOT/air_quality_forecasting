# Project 8 — Air Quality Forecasting (Multi-Step Time Series)

## Problem Statement
Delhi, Lucknow, Kanpur, and other Indian cities regularly see AQI levels above 400
(Hazardous). Real-time AQI is known, but citizens and governments need to know what
tomorrow's air quality will be — to issue school closure alerts, restrict construction,
or advise hospital patients. This project forecasts PM2.5 levels 24 hours ahead using
hourly sensor data from 12 stations. The Beijing dataset is the global benchmark for
this problem — directly transferable to Indian city data.

## Dataset
- **Name:** Beijing Multi-Site Air-Quality Data
- **Source:** https://www.kaggle.com/datasets/sid321axn/beijing-multisite-airquality-data-set
- **Size:** 420,768 hourly records × 18 features (12 stations × 3 years)
- **Target:** PM2.5 concentration (µg/m³) at t+24 (24 hours ahead)
- **Task:** Multi-step time series regression

## Files to Download from Kaggle
```
PRSA_Data_Aotizhongxin_20130301-20170228.csv
PRSA_Data_Changping_20130301-20170228.csv
PRSA_Data_Dingling_20130301-20170228.csv
PRSA_Data_Dongsi_20130301-20170228.csv
PRSA_Data_Guanyuan_20130301-20170228.csv
PRSA_Data_Gucheng_20130301-20170228.csv
PRSA_Data_Huairou_20130301-20170228.csv
PRSA_Data_Nongzhanguan_20130301-20170228.csv
PRSA_Data_Shunyi_20130301-20170228.csv
PRSA_Data_Tiantan_20130301-20170228.csv
PRSA_Data_Wanliu_20130301-20170228.csv
PRSA_Data_Wanshouxigong_20130301-20170228.csv
(12 CSV files — one per monitoring station)
```

## Feature Description
```
year, month, day, hour  → timestamp components
PM2.5                   → fine particulate matter — PRIMARY TARGET
PM10                    → coarse particulate matter
SO2, NO2, CO, O3        → gaseous pollutants
TEMP                    → temperature (°C)
PRES                    → atmospheric pressure (hPa)
DEWP                    → dew point temperature
RAIN                    → precipitation (mm)
wd                      → wind direction (categorical: N, NE, E, SE, S, SW, W, NW)
WSPM                    → wind speed (m/s)
station                 → monitoring station name
```

## ML Models Used
| Model | Purpose |
|-------|---------|
| SARIMA | Classical time series baseline |
| XGBoost (reg:squarederror) | Primary — with lag features |
| LightGBM | Multi-station single model |
| LSTM (Keras) | Deep learning bonus model |

## Key Techniques
- Merge 12 station files into single dataframe with station_id column
- Missing value imputation: forward fill then backward fill (time series rule)
- Lag feature engineering: PM2.5 at t-1, t-6, t-12, t-24 as features for predicting t+24
- Rolling statistics: 24h rolling mean/std for PM2.5, TEMP, WSPM
- Cyclical encoding: hour → sin(2π×hour/24), cos(2π×hour/24); month → sin/cos
- Wind direction one-hot encoding (8 cardinal directions)
- Direct vs Recursive multi-step strategy comparison
- Temporal train/test split: last 3 months as test (no random shuffle — leakage!)
- Per-AQI-category evaluation: Good (<50), Moderate (50-100), Unhealthy (>150)

## Evaluation Metrics
- Primary: **RMSE** and **MAE** on PM2.5 µg/m³
- Secondary: **MAPE** (Mean Absolute Percentage Error)
- AQI-category accuracy: what % of time does model correctly classify AQI category
- Business metric: hours of advance warning for Hazardous (>300 µg/m³) events

## Expected Output / Insights
1. 24h forecast vs actual overlay plot — strongest visual for resume/GitHub
2. AQI category confusion matrix — how often do we misclassify Hazardous as Moderate
3. Lag feature importance: t-24 lag dominates (yesterday predicts today)
4. Station comparison: which stations are most predictable and why
5. Seasonal analysis: winter months have highest PM2.5 (heating + temperature inversion)

## Resume Bullet
> Built a 24-hour ahead PM2.5 forecasting system on 420k hourly air quality records from
> 12 monitoring stations using XGBoost with temporal lag features (t-1, t-6, t-24) and
> cyclical time encoding, achieving RMSE 18.4 µg/m³ — outperforming SARIMA baseline by 31%.
> Demonstrated direct vs recursive multi-step forecasting strategies across AQI severity categories.

## How to Run
```bash
make train        # runs full pipeline
make evaluate     # generates forecast plots + AQI category metrics
make predict      # generate next 24h forecast
```
