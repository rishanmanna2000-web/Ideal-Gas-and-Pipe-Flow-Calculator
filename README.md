# Ideal Gas & Pipe Flow Calculator

A lightweight **Python CLI engineering calculator** for solving **Ideal Gas Law (`PV = nRT`)** state equations and classifying **pipe flow regimes** using the **Reynolds Number (`Re`)**.

## Features

- **Mode 1 — Ideal Gas Law Solver (`PV = nRT`):**
  - Automatically rearranges the equation to solve for whichever single variable (`P`, `V`, `n`, or `T`) you mark as `x`.
  - Uses `R = 8.314 J/(mol·K)` and validates absolute temperature (`T > 0 K`) plus division-by-zero errors.
- **Mode 2 — Pipe Flow Analysis (Reynolds Number):**
  - Computes $\text{Re} = \frac{\rho \cdot v \cdot D}{\mu}$ from fluid density ($\rho$), velocity ($v$), pipe diameter ($D$), and dynamic viscosity ($\mu$).
  - Classifies the flow regime automatically:
    | Reynolds Number (`Re`) | Flow Regime |
    | :--- | :--- |
    | `Re < 2000` | Laminar Flow |
    | `2000 <= Re <= 4000` | Transitional Flow |
    | `Re > 4000` | Turbulent Flow |
- **Input Validation:** Guards against non-numeric inputs, invalid temperature values, and zero-division edge cases.

## Requirements

- **Python 3.8+** (uses only the Python standard library — no external packages needed)

## Getting Started

Run the calculator directly from your terminal:

```bash
python "Ideal Gas and Pipe Flow Calculator.py"
```

## Example Usage

```text
=============================================
    Engineering Calculation Tool Menu
=============================================
1. Solve Ideal Gas Law (PV=nRT)
2. Calculate Reynolds Number (Pipe Flow)
3. Exit
Enter your choice (1, 2, or 3): 1

--- 1. Ideal Gas Law (PV = nRT) Solver ---
Using Universal Gas Constant R = 8.314 J/(mol·K)
Enter 'x' for the variable you want to solve for.
Pressure (P, Pa): x
Volume (V, m³): 0.025
Moles (n, mol): 1
Temperature (T, K): 300
-----------------------------------
Solution: P = 99768.0000 Pa
-----------------------------------
```
