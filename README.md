# 🏪 Retail Site Selection Platform

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.27-red)
![Folium](https://img.shields.io/badge/Folium-Maps-green)

## Overview
Geospatial analytics platform scoring **340 Victorian suburbs** for Woolworths retail expansion strategy, combining Melbourne property market data with competitive intelligence.

## Results
| Metric | Value |
|--------|-------|
| Suburbs Analysed | 340 |
| High Potential Sites | 10+ |
| Existing Woolworths Mapped | 20 |
| Coles Competitors Mapped | 15 |

## Scoring Model
```
Final Score = 30% Income + 25% Market Size + 25% Competition + 20% Cannibalization
```

## Key Finding
Inner Melbourne is saturated - optimal expansion opportunity lies in outer growth corridors (Pakenham, Healesville, Bacchus Marsh) where population is growing but retail infrastructure hasn't caught up.

## Features
- Interactive Folium map with colour-coded suburb scoring
- Cannibalization risk analysis
- Competitive proximity modeling (Coles vs Woolworths)
- Revenue projection calculator
- Region filtering and score controls

## Tech Stack
Pandas, Folium, Streamlit, Plotly, scikit-learn, NumPy

## Data Sources
- Melbourne Housing Market Dataset (Kaggle) - property prices as income proxy
- Australian Postcodes Dataset - geographic coordinates

## Installation
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Author
**Saif Ullah** | [GitHub](https://github.com/saif06910)