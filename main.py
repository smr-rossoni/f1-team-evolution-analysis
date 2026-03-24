import pandas as pd
import matplotlib.pyplot as plt

# ──────────────────────────────────────────
# STEP 1 - LOAD DATA FROM CSV FILES
# ──────────────────────────────────────────

standings = pd.read_csv("datas/constructor_standings.csv")
constructors = pd.read_csv("datas/constructors.csv")
races = pd.read_csv("datas/races.csv")

# ──────────────────────────────────────────
# STEP 2 - JOIN THE TABLES TOGETHER
# (like VLOOKUP in excel - connecting tables by a common column)
# ──────────────────────────────────────────

df = pd.merge(standings, races[["raceId", "year", "round"]], on="raceId")
df = pd.merge(df, constructors[["constructorId", "name"]], on="constructorId")

# ──────────────────────────────────────────
# STEP 3 - FILTER ONE SEASON
# ──────────────────────────────────────────

YEAR = 2023  # 👈 change this to any year you want

df_season = df[df["year"] == YEAR].copy()

# ──────────────────────────────────────────
# STEP 4 - CALCULATE POINTS PER RACE
# points in the CSV are cumulative (they keep adding up)
# so we subtract the previous round to get points per race
# ──────────────────────────────────────────

df_season = df_season.sort_values(["name", "round"])

df_season["points_in_race"] = df_season.groupby("name")["points"].diff().fillna(
    df_season["points"]
)

# ──────────────────────────────────────────
# STEP 5 - SPLIT SEASON IN HALF AND CALCULATE EVOLUTION
# ──────────────────────────────────────────

total_rounds = df_season["round"].max()
half = total_rounds // 2

first_half = df_season[df_season["round"] <= half].groupby("name")["points_in_race"].mean().rename("avg_first_half")
second_half = df_season[df_season["round"] > half].groupby("name")["points_in_race"].mean().rename("avg_second_half")

comparison = pd.merge(first_half, second_half, on="name")
comparison["evolution"] = comparison["avg_second_half"] - comparison["avg_first_half"]
comparison = comparison.sort_values("evolution", ascending=False).reset_index()

# ──────────────────────────────────────────
# STEP 6 - DYNAMIC ANALYSIS
# here we look at the data and automatically generate insights
# ──────────────────────────────────────────

best = comparison.iloc[0]   # most improved team
worst = comparison.iloc[-1]  # most declined team

# teams that improved (evolution > 0)
improved = comparison[comparison["evolution"] > 0]

# teams that declined (evolution < 0)
declined = comparison[comparison["evolution"] < 0]

# team that scored most points overall
total_points = df_season.groupby("name")["points_in_race"].sum().sort_values(ascending=False)
dominant = total_points.index[0]  # team with most total points

# team that improved the most in % (relative to their first half)
comparison["evolution_pct"] = (
    (comparison["avg_second_half"] - comparison["avg_first_half"])
    / comparison["avg_first_half"].replace(0, 1)  # avoid division by zero
    * 100
)
best_pct = comparison.sort_values("evolution_pct", ascending=False).iloc[0]

print(f"\n📊 SEASON {YEAR} ANALYSIS")
print(f"{'─'*50}")
print(f"🏆 Most improved team: {best['name']} ({best['evolution']:+.2f} avg pts/race)")
print(f"📉 Most declined team: {worst['name']} ({worst['evolution']:+.2f} avg pts/race)")
print(f"👑 Most dominant team: {dominant} ({total_points[dominant]:.0f} total points)")
print(f"📈 Biggest % improvement: {best_pct['name']} ({best_pct['evolution_pct']:+.1f}%)")
print(f"\n✅ Teams that improved: {', '.join(improved['name'].tolist())}")
print(f"❌ Teams that declined: {', '.join(declined['name'].tolist())}")

# ──────────────────────────────────────────
# STEP 7 - CREATE THE CHART
# ──────────────────────────────────────────

fig, axes = plt.subplots(1, 2, figsize=(16, 6))  # create 2 charts side by side

# ── CHART 1: evolution (first half vs second half) ──
colors = ["green" if x > 0 else "red" for x in comparison["evolution"]]

axes[0].bar(comparison["name"], comparison["evolution"], color=colors)
axes[0].set_title(f"Which teams improved in {YEAR}?", fontsize=13)
axes[0].set_xlabel("Team")
axes[0].set_ylabel("Avg pts/race (2nd half minus 1st half)")
axes[0].axhline(y=0, color="black", linewidth=1)
axes[0].tick_params(axis="x", rotation=45)

# add value labels on top of each bar so its easier to read
for bar, value in zip(axes[0].patches, comparison["evolution"]):
    axes[0].text(
        bar.get_x() + bar.get_width() / 2,  # center of the bar
        bar.get_height() + 0.1,             # slightly above the bar
        f"{value:+.1f}",                    # the value with + or - sign
        ha="center", fontsize=9
    )

# ── CHART 2: total points per team ──
axes[1].bar(total_points.index, total_points.values, color="steelblue")
axes[1].set_title(f"Total points per team in {YEAR}", fontsize=13)
axes[1].set_xlabel("Team")
axes[1].set_ylabel("Total points")
axes[1].tick_params(axis="x", rotation=45)

# add value labels on top of each bar
for bar, value in zip(axes[1].patches, total_points.values):
    axes[1].text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 1,
        f"{value:.0f}",
        ha="center", fontsize=9
    )

plt.suptitle(f"F1 {YEAR} Season Analysis", fontsize=15, fontweight="bold")
plt.tight_layout()
plt.savefig(f"evolution_{YEAR}.png")
plt.show()