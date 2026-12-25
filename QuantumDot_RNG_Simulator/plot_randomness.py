import matplotlib.pyplot as plt
import seaborn as sns
from main import generate_simulated_qrns

def plot_distribution(data):
    sns.histplot(data, kde=False, bins=2)
    plt.title("Distribution of Simulated QD-Based Random Numbers")
    plt.xlabel("Value")
    plt.ylabel("Frequency")
    plt.xticks([0, 1])
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    data = generate_simulated_qrns(1000)
    plot_distribution(data)
