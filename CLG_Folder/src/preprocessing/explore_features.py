import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

RAW_DATA_PATH = "data/raw"
LOGS_PATH = "logs"


def load_all_csv():
    print("🔍 Loading all CSV files from:", RAW_DATA_PATH)
    dfs = []

    for root, dirs, files in os.walk(RAW_DATA_PATH):
        for file in files:
            if file.endswith(".csv"):
                file_path = os.path.join(root, file)
                print(f"   ✔ Loading {file_path}")

                # FIX 1: Encoding error fix
                try:
                    df = pd.read_csv(file_path, encoding="latin1", low_memory=False)
                except Exception:
                    df = pd.read_csv(file_path, encoding="ISO-8859-1", low_memory=False)

                # FIX 2: Clean column names (remove spaces, tabs, BOM)
                df.columns = df.columns.str.strip()

                dfs.append(df)

    if len(dfs) == 0:
        raise ValueError("❌ No CSV files found in data/raw. Add datasets first.")

    combined_df = pd.concat(dfs, ignore_index=True)
    print(f"\n📌 Total rows loaded: {combined_df.shape[0]}")
    print(f"📌 Total features: {combined_df.shape[1]}\n")

    return combined_df


def clean_dataset(df):
    print("🧹 Cleaning INF and NaN values...")

    df.replace([np.inf, -np.inf], np.nan, inplace=True)

    before = df.shape[0]
    df.dropna(inplace=True)
    after = df.shape[0]

    print(f"   ✔ Removed {before - after} rows with NaN/INF\n")
    return df


def explore_basic_info(df):
    print("📊 Dataset Info:")
    print(df.info())

    # Save list of all features
    feature_list_path = os.path.join(LOGS_PATH, "feature_list.txt")
    with open(feature_list_path, "w") as f:
        for col in df.columns:
            f.write(col + "\n")

    print(f"   ✔ Feature list saved to logs/feature_list.txt\n")


def explore_descriptive_stats(df):
    print("📈 Generating descriptive statistics...")
    stats = df.describe()
    stats_path = os.path.join(LOGS_PATH, "descriptive_stats.csv")
    stats.to_csv(stats_path)
    print(f"   ✔ Descriptive statistics saved to logs/descriptive_stats.csv\n")


def explore_label_distribution(df):
    print("⚖ Checking Label distribution...")

    if "Label" not in df.columns:
        print("❌ No 'Label' column found even after cleaning.")
        print("   Columns detected:", df.columns.tolist())
        return

    print("\n📌 Label Counts:")
    print(df["Label"].value_counts())

    # Save plot
    plt.figure(figsize=(10, 4))
    df["Label"].value_counts().plot(kind="bar")
    plt.title("Attack / Benign Label Distribution")
    plt.xlabel("Label")
    plt.ylabel("Count")
    plt.tight_layout()

    label_plot_path = os.path.join(LOGS_PATH, "label_distribution.png")
    plt.savefig(label_plot_path)
    plt.close()

    print(f"   ✔ Label distribution saved to logs/label_distribution.png\n")


def correlation_heatmap(df):
    print("🔥 Generating correlation heatmap...")

    numeric_df = df.select_dtypes(include=[np.number])

    plt.figure(figsize=(18, 12))
    sns.heatmap(numeric_df.corr(), cmap="coolwarm", linewidths=0.5)
    plt.title("Feature Correlation Heatmap")

    heatmap_path = os.path.join(LOGS_PATH, "correlation_heatmap.png")
    plt.savefig(heatmap_path)
    plt.close()

    print(f"   ✔ Correlation heatmap saved to logs/correlation_heatmap.png\n")


def main():
    # Make sure logs folder exists
    if not os.path.exists(LOGS_PATH):
        os.makedirs(LOGS_PATH)

    df = load_all_csv()
    df = clean_dataset(df)
    explore_basic_info(df)
    explore_descriptive_stats(df)
    explore_label_distribution(df)
    correlation_heatmap(df)

    print("🎉 Exploration completed successfully!")
    print("📁 Check your logs/ folder for saved results.\n")


if __name__ == "__main__":
    main()
