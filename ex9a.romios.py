import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def main():
    np.random.seed(0)
    n = 50

    # Step 1: Generate 50 random float numbers between -10 and 10
    rand_arr = np.random.uniform(-10, 10, n)
    df = pd.DataFrame({'X': rand_arr})

    # Step 2: Compute two new functions
    df['(X-3)^2'] = (df['X'] - 3) ** 2
    df['(X^3 - 2)'] = df['X'] ** 3 - 2

    # Step 3: Create a histogram of X values
    plt.figure()
    plt.hist(df['X'], bins=10, color='gray', edgecolor='black')
    plt.title('Histogram of X')
    plt.xlabel('X values')
    plt.ylabel('Frequency')
    plt.savefig("histogram.png")

    # Step 4: Scatter plot of both functions
    plt.figure()
    plt.scatter(df['X'], df['(X-3)^2'], color='blue', label='(X-3)^2')
    plt.scatter(df['X'], df['(X^3 - 2)'], color='red', label='X^3 - 2')
    plt.title("Scatter Plot of Functions")
    plt.xlabel("X")
    plt.ylabel("Function values")
    plt.legend()
    plt.savefig("scatter_plot.png")

    # Step 5: Sort by X and plot both functions
    df_sorted = df.sort_values('X')
    plt.figure()
    plt.plot(df_sorted['X'], df_sorted['(X-3)^2'], color='blue', label='(X-3)^2')
    plt.plot(df_sorted['X'], df_sorted['(X^3 - 2)'], color='red', label='X^3 - 2')
    plt.title("Sorted Line Plot")
    plt.xlabel("Sorted X")
    plt.ylabel("Function values")
    plt.legend()
    plt.savefig("sorted_line_plot.png")

    # Step 6: Create a new column of 50 evenly spaced values between -10 and 10
    linspace_arr = np.linspace(-10, 10, n)
    df['X_new'] = linspace_arr

    # Step 7: Compute the two functions again using the new X values
    df['(X_new-3)^2'] = (df['X_new'] - 3) ** 2
    df['(X_new^3 - 2)'] = df['X_new'] ** 3 - 2

    # Step 8: Plot the new functions
    plt.figure()
    plt.plot(df['X_new'], df['(X_new-3)^2'], color='blue', label='(X_new-3)^2')
    plt.plot(df['X_new'], df['(X_new^3 - 2)'], color='red', label='X_new^3 - 2')
    plt.title("Functions on Evenly Spaced X_new")
    plt.xlabel("X_new")
    plt.ylabel("Function values")
    plt.legend()
    plt.savefig("functions_on_linspace.png")

    # Export final DataFrame to CSV
    df.to_csv("output_data.csv", index=False)

if __name__ == "__main__":
    main()
