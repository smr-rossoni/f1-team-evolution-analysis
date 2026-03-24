# 🏎️ F1 Team Evolution Analysis
Analysis of which Formula 1 teams improved or declined throughout a season.

## 📊 What this project does
- Loads F1 historical data from CSV files
- Calculates how many points each team scored **per race**
- Splits the season in half and compares the averages
- Shows which teams improved or declined in the second half
- Generates charts and prints a summary

## 💡 Key Question
> **Which team evolved the most during the season?**

## 📸 Example Output (2023 Season)
📊 SEASON 2023 ANALYSIS ────────────────────────────────────────────────── 🏆 Most improved team: McLaren (+11.64 avg pts/race) 📉 Most declined team: Aston Martin (-8.00 avg pts/race) 👑 Most dominant team: Red Bull (860 total points) 📈 Biggest % improvement: AlphaTauri (+1050.0%)
✅ Teams that improved: McLaren, Ferrari, Alpine F1 Team, AlphaTauri, Williams ❌ Teams that declined: Alfa Romeo, Haas F1 Team, Mercedes, Red Bull, Aston Martin

## 🛠️ Technologies used
- Python 3.9
- Pandas
- Matplotlib

## 📁 Data source
Data downloaded from Kaggle:
[Formula 1 World Championship Dataset](https://www.kaggle.com/datasets/rohanrao/formula-1-world-championship-1950-2020)

## ▶️ How to run
1. Clone the repository
2. Install the dependencies
3. Run the script

## ```bash
pip3 install pandas matplotlib
python3 main.py

## 📈 Charts generated
Chart	Description
Left	Which teams improved (green) or declined (red)
Right	Total points per team in the season

## Author
Made by Samara Rossoni
LinkedIn: www.linkedin.com/in/samara-rossoni
GitHub: [https://github.com/smr-rossoni]