# 🛺 Rapido vs Meter Auto — Chennai Fare Analysis

> Is Rapido actually cheaper than a meter auto in Chennai?
> A data-driven answer using real personal ride data.

---

## 📌 Project Status
- [x] Phase 1 — Data collection (55 rides logged)
- [x] Phase 2 — Core analysis complete
- [ ] Phase 3 — Weekday vs Weekend pricing (ongoing)
- [ ] Phase 4 — Rainy day surge analysis (ongoing)
- [ ] Phase 5 — Bike vs Auto comparison (ongoing)

---

## 📊 Dataset
| Field | Details |
|---|---|
| Source | Rapido app (personal ride history) |
| Period | February 2026 – April 2026 |
| Total rows | 55 rides |
| After cleaning | 19 completed Auto rides |

**Meter Auto fare formula:**
Rs.25 (base) + Rs.14 x distance (km) — Tamil Nadu government regulated rate

---

## 🔍 Key Findings

### Q1: Who is cheaper overall?
| | Rapido Auto | Meter Auto |
|---|---|---|
| Average Fare | Rs.145.3 | Rs.126.7 |
| Cheaper in | 7/19 rides (37%) | 12/19 rides (63%) |

> Meter auto is cheaper on average by Rs.18.6

### Q2: Where is Rapido cheaper?
| Route | Rapido vs Meter | Verdict |
|---|---|---|
| Pallavaram to Central (Peak) | -16.7% | Rapido cheaper |
| Agaram Perambur | -7.9% | Rapido cheaper |
| Thiruvalluvar Nagar | +1.5% | Rapido costlier |
| Vasantha Vihar | +6.7% | Rapido costlier |
| Anna Nagar to T Nagar (Traffic) | +10.2% | Rapido costlier |
| Akbar Square | +22.7% | Rapido costlier |
| Koyambedu to Anna Nagar (Peak) | +23.4% | Rapido costlier |

---

## 📈 Visualizations

### Chart 1 — Average Fare Comparison
![Average Fare](charts/chart1_avg_fare.png)

### Chart 2 — Savings per Ride
![Savings per Ride](charts/chart2_savings.png)

### Chart 3 — Location wise Overpay
![Location Overpay](charts/chart3_location.png)

---

## 🛠️ Tools Used
| Tool | Purpose |
|---|---|
| Python | Core analysis |
| pandas | Data cleaning and analysis |
| matplotlib | Visualizations |
| GitHub | Version control and publishing |

---

## ▶️ How to Run
```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/rapido-analysis.git
cd rapido-analysis

# Install dependencies
pip install pandas matplotlib

# Run the analysis
python analysis.py
```

---

## 🗂️ Project Structure
```
rapido-analysis/
│
├── data/
│   └── dataset.csv
│
├── charts/
│   ├── chart1_avg_fare.png
│   ├── chart2_savings.png
│   └── chart3_location.png
│
├── analysis.py
└── README.md
```

---

## 🚧 Coming Next
- Weekday vs Weekend pricing pattern
- Rainy day surge analysis
- Bike vs Auto comparison
- Ola/Uber Auto comparison

---

## 👤 Author
SHRUTHI.TH
Data Analyst Intern | Chennai

---
*Data collected personally via Rapido app.
Meter fares calculated using Tamil Nadu government regulated rates.*
