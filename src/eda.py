import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from .config import PROCESSED_DATA, FIGURE_DIR

def run_eda():
    df = pd.read_csv(PROCESSED_DATA, parse_dates=["date"])
    FIGURE_DIR.mkdir(exist_ok=True)

    plt.figure(figsize=(11, 6))
    sns.lineplot(data=df, x="date", y="value", hue="country")
    plt.title("Country Time-Series Trends")
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "country_trends.png", dpi=140)
    plt.close()

    summary = df.groupby("country", as_index=False)["value"].mean()
    plt.figure(figsize=(9, 5))
    sns.barplot(data=summary, x="country", y="value")
    plt.xticks(rotation=25, ha="right")
    plt.title("Average Value by Country")
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "country_average.png", dpi=140)
    plt.close()

if __name__ == "__main__":
    run_eda()
