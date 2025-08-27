# py: plot a simple line chart and bar chart using matplotlib

import matplotlib.pyplot as plt


def main():
    # Line chart
    x = [1, 2, 3, 4, 5]
    y = [1, 4, 9, 16, 25]
    plt.figure(figsize=(6, 4))
    plt.plot(x, y, marker="o", label="y = x^2")
    plt.title("Line Chart Example")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.grid(True)
    plt.savefig("line_chart_043.png")
    print("Saved line_chart_043.png")

    # Bar chart
    categories = ["A", "B", "C", "D"]
    values = [10, 24, 36, 18]
    plt.figure(figsize=(6, 4))
    plt.bar(categories, values, color="skyblue")
    plt.title("Bar Chart Example")
    plt.xlabel("Category")
    plt.ylabel("Value")
    plt.savefig("bar_chart_043.png")
    print("Saved bar_chart_043.png")


if __name__ == "__main__":
    main()

