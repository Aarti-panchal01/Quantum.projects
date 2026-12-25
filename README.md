# Quantum projects

**Seven small Python projects I built in April 2025 to teach myself quantum physics, before I did any research in it.**

![Energy levels in a quantum dot rise sharply as the dot gets smaller](docs/semiconductor-dots.png)

## Why I built them

I was in my second semester and wanted to join the QuaNaD Lab, which works on quantum dots and semiconductor physics. I had no research to show. So I built things that proved I could learn the subject: a simulation first, then small apps that made one idea at a time visible.

They did their job. They led to lab work on a [2-qubit computer using liquid-state NMR](https://aarti-tech-portfolio.vercel.app/blog/2-qubit-quantum-computer-liquid-state-nmr/), and then to an interest in [quantum-enhanced sensing](https://aarti-tech-portfolio.vercel.app/blog/quantum-enhanced-neuromorphic-sensing/).

## What's inside

| Project | What it shows | How quantum is it? |
|---|---|---|
| [Semiconductor quantum dots](Semiconductor_QD_Project) | Why smaller dots have higher energy levels, using the particle-in-a-box model | **Real physics**, in a simple model |
| [Quantum dot visualizer](qdot_visualizer_ml) | Fits a curve to dot size against emitted colour | Made-up data with the right general shape |
| [Prisoner's dilemma](quantum_prisoners_dilemma) | A "quantum" player's choice comes from a random bit | Asks a real quantum random number service, and falls back to normal random numbers if that fails |
| [Dice game](quantum_dice_game) | Compares two dice as a chart | The "quantum" die is just a biased die |
| [Stock simulator](quantum_stock_simulator) | A random walk you can adjust | Ordinary random numbers |
| [Random number generator](QuantumDot_RNG_Simulator) | Plots zeros and ones | Ordinary random numbers |
| [Message encryptor](qdot_crypt_encryptor) | Encrypts and decrypts a message | Ordinary encryption. The key comes from normal random numbers, so don't use it for real secrets |

I called several of these "quantum-inspired" back then. Today I'd say it more plainly, so the last column does.

| | |
|---|---|
| ![Dot visualizer](docs/dot-visualizer.png) | ![Dice game](docs/dice.png) |
| ![Prisoner's dilemma](docs/prisoners-dilemma.png) | ![Stock simulator](docs/stock-walk.png) |

## Run one

```bash
pip install -r requirements.txt
streamlit run Semiconductor_QD_Project/QuantumDot_App.py
```

Swap in `qdot_visualizer_ml/app.py`, `quantum_dice_game/app.py`, `quantum_prisoners_dilemma/app.py` or `quantum_stock_simulator/quantum_stock_simulator.py`. The other two run with plain `python`. All seven were run again in December 2026.

## What I learned

- What confinement means: squeeze an electron into a smaller space and its energy goes up.
- How to turn an equation into something a person can play with.
- That "quantum-inspired" can hide the fact that nothing quantum is happening.

## With more time

- Replace the made-up colour data with measured values from published papers.
- Redo the prisoner's dilemma as a real quantum game with entangled players, in Qiskit.
- Move the best one online so nobody has to install anything.

## Status

Finished. These are a record of where I started. The `.md` files with random names are the articles I wrote about each project.
