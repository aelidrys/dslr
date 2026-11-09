import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def plot_auc(metrics_lists):
    fig, axes = plt.subplots(1, 2, figsize=(20, 10))
    for cl, metrics in metrics_lists.items():
        auc_list, loss_list = metrics
        axes[0].plot(auc_list, label=f'Class {cl} AUC')
        axes[1].plot(loss_list, label=f'Class {cl} Loss')
    axes[0].set_title('AUC over Epochs for Each Class')
    axes[0].set_xlabel('Epochs')
    axes[0].set_ylabel('AUC')
    axes[0].legend()
    axes[0].grid()

    axes[1].set_title('Loss over Epochs for Each Class')
    axes[1].set_xlabel('Epochs')
    axes[1].set_ylabel('Loss')
    axes[1].legend()
    axes[1].grid()
    plt.show()