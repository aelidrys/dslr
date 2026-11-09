import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import argparse
import sys


def show_all_courses_histograms(data):
    fig, axes = plt.subplots(nrows=4, ncols=4, figsize=(30, 18))
    columns = data.select_dtypes(include=['float']).columns
    for i, col in enumerate(columns):
        ax = axes[i // 4, i % 4]
        sns.histplot(data=data, x=col, hue='Hogwarts House', element="poly", ax=ax)
        ax.set_title(f"Score Distribution: {col}")
        ax.set_xlabel("")
        ax.set_ylabel("Frequency")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    parcer = argparse.ArgumentParser(description="Histogram expect dataset in a .csv file")
    parcer.add_argument("file",  help="CSV file to describe")
    args = parcer.parse_args()
    file_name = args.file
 
    try:
        data = pd.read_csv(file_name)
    except Exception as e:
        print(f"Error reading file: {e}.")
        exit(1)
   
    # show histograms for all courses
    show_all_courses_histograms(data)
