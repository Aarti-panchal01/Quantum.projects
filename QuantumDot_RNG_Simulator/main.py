import numpy as np

def generate_simulated_qrns(n=1000):
    return np.random.randint(0, 2, size=n)

if __name__ == "__main__":
    qrns = generate_simulated_qrns()
    print("First 50 Quantum Dot-Inspired Random Numbers:")
    print(qrns[:50])
