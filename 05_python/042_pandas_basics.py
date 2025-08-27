# py: create a pandas dataframe, filter rows, and compute aggregates

import pandas as pd


def main():
    # Create DataFrame from dict
    data = {
        "name": ["Alice", "Bob", "Charlie", "Diana"],
        "age": [25, 32, 37, 29],
        "city": ["NY", "SF", "LA", "NY"],
        "salary": [70000, 80000, 120000, 95000],
    }
    df = pd.DataFrame(data)
    print("DataFrame:\n", df, "\n")

    # Select column
    print("Names:\n", df["name"], "\n")

    # Filter rows
    print("People older than 30:\n", df[df["age"] > 30], "\n")

    # Group by city and compute average salary
    avg_salary = df.groupby("city")["salary"].mean()
    print("Average salary by city:\n", avg_salary, "\n")

    # Add computed column
    df["salary_k"] = df["salary"] / 1000
    print("With salary_k column:\n", df, "\n")

    # Aggregate multiple stats
    stats = df["age"].agg(["min", "max", "mean"])
    print("Age stats:\n", stats)


if __name__ == "__main__":
    main()

