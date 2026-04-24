import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Read the CSV file (looks for XXhq.csv in the same directory as this script)
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, "XXhq.csv")

df = pd.read_csv(csv_path, skiprows=12, on_bad_lines="skip")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Check available columns
print("Available columns:", df.columns.tolist())

# Update these variables with the correct column names
weight_col = "q66 - How do you describe your weight?"
lose_weight_col = "q67 - Are you trying to lose weight?"

# Check if the column names are in the file
if weight_col not in df.columns or lose_weight_col not in df.columns:
    print("\nERROR: One or more required columns not found in the CSV.")
    if weight_col not in df.columns:
        print(f"  Missing: '{weight_col}'")
    if lose_weight_col not in df.columns:
        print(f"  Missing: '{lose_weight_col}'")
    print("\nPlease update the column names to match your CSV file.")
else:
    # Show how many people answered each way
    print("\nWeight description counts:")
    print(df[weight_col].value_counts())
    print("\nTrying to lose weight counts:")
    print(df[lose_weight_col].value_counts())

    # Find people who said they are slightly or very overweight
    overweight = df[(df[weight_col] == "D") | (df[weight_col] == "E")]

    if overweight.empty:
        print("\nNo overweight respondents found (no 'D' or 'E' responses).")
    else:
        # From those people, find who said they are trying to lose weight
        trying_to_lose = overweight[overweight[lose_weight_col] == "A"]

        # Print how many
        print("\nOverweight people trying to lose weight:", len(trying_to_lose))

        # Calculate the percent
        percent = (len(trying_to_lose) / len(overweight)) * 100

        # Print final answer
        print(
            "Percent of overweight people trying to lose weight: {:.2f}%".format(
                percent
            )
        )

        # Make graph
        sns.countplot(x=lose_weight_col, data=overweight)
        plt.title("Are overweight people trying to lose weight?")
        plt.xlabel("Q67 Response")
        plt.ylabel("Count")
        plt.tight_layout()
        plt.savefig(os.path.join(script_dir, "weight_analysis.png"))
        print("\nPlot saved to weight_analysis.png")
        plt.show()
