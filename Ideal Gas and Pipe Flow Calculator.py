from typing import Optional

# --- CONSTANTS ---
R_GAS_CONSTANT = 8.314
RE_LAMINAR_THRESHOLD = 2000
RE_TURBULENT_THRESHOLD = 4000


def get_float_input(prompt: str, min_val: float = 0.0) -> Optional[float]:
    """Prompt until the user enters a valid float strictly greater than min_val."""
    while True:
        try:
            value = float(input(prompt))
            if value <= min_val:
                print(f"Error: Value must be greater than {min_val}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")
        except (EOFError, KeyboardInterrupt):
            return None


def ideal_gas_law_solver() -> None:
    """Solve for the missing variable ('x') in the Ideal Gas Law: PV = nRT."""
    print("\n--- 1. Ideal Gas Law (PV = nRT) Solver ---")
    print(f"Using Universal Gas Constant R = {R_GAS_CONSTANT} J/(mol·K)")
    print("Enter 'x' for the variable you want to solve for.")

    try:
        inputs = {
            "P": input("Pressure (P, Pa): ").strip(),
            "V": input("Volume (V, m³): ").strip(),
            "n": input("Moles (n, mol): ").strip(),
            "T": input("Temperature (T, K): ").strip(),
        }
    except (EOFError, KeyboardInterrupt):
        print("\nInput cancelled.")
        return

    unknown_var: Optional[str] = None
    known_values: dict[str, float] = {}

    for key, value_str in inputs.items():
        if value_str.lower() == "x":
            if unknown_var is not None:
                print("\nError: Please enter 'x' for ONLY one unknown variable.")
                return
            unknown_var = key
        else:
            try:
                value = float(value_str)
                if key == "T" and value <= 0:
                    print("\nError: Absolute temperature (T) must be greater than 0 K.")
                    return
                known_values[key] = value
            except ValueError:
                print(f"\nError: Invalid numerical input for {key}.")
                return

    if unknown_var is None:
        print("\nError: Please enter 'x' for one variable to solve for.")
        return

    P = known_values.get("P")
    V = known_values.get("V")
    n = known_values.get("n")
    T = known_values.get("T")

    try:
        if unknown_var == "P":
            result = (n * R_GAS_CONSTANT * T) / V
            unit = "Pa"
        elif unknown_var == "V":
            result = (n * R_GAS_CONSTANT * T) / P
            unit = "m³"
        elif unknown_var == "n":
            result = (P * V) / (R_GAS_CONSTANT * T)
            unit = "mol"
        elif unknown_var == "T":
            result = (P * V) / (n * R_GAS_CONSTANT)
            unit = "K"
        else:
            raise ValueError("Unknown variable identity.")

        print("-" * 35)
        print(f"Solution: {unknown_var} = {result:.4f} {unit}")
        print("-" * 35)
    except ZeroDivisionError:
        print("\nCalculation Error: Division by zero. Check that input values (especially V, n, P) are not zero.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")


def reynolds_number_solver() -> None:
    """Calculate the Reynolds number (Re = rho * v * D / mu) and classify flow regime."""
    print("\n--- 2. Pipe Flow Analysis (Reynolds Number) Solver ---")

    rho = get_float_input("Fluid Density (ρ, kg/m³): ")
    if rho is None:
        return

    v = get_float_input("Fluid Velocity (v, m/s): ")
    if v is None:
        return

    D = get_float_input("Pipe Diameter (D, m): ")
    if D is None:
        return

    mu = get_float_input("Dynamic Viscosity (μ, Pa·s): ")
    if mu is None:
        return

    try:
        reynolds_number = (rho * v * D) / mu

        if reynolds_number < RE_LAMINAR_THRESHOLD:
            flow_regime = "Laminar Flow (Smooth, predictable layers)"
        elif reynolds_number <= RE_TURBULENT_THRESHOLD:
            flow_regime = "Transitional Flow (Unpredictable, mix of laminar/turbulent)"
        else:
            flow_regime = "Turbulent Flow (Chaotic, high mixing)"

        print("-" * 35)
        print(f"Calculated Reynolds Number (Re): {reynolds_number:.2f}")
        print(f"Flow Regime: {flow_regime}")
        print("-" * 35)
    except ZeroDivisionError:
        print("\nCalculation Error: Dynamic Viscosity (μ) cannot be zero.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")


def main() -> None:
    while True:
        print("\n=============================================")
        print("    Engineering Calculation Tool Menu")
        print("=============================================")
        print("1. Solve Ideal Gas Law (PV=nRT)")
        print("2. Calculate Reynolds Number (Pipe Flow)")
        print("3. Exit")

        try:
            choice = input("Enter your choice (1, 2, or 3): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting tool. Goodbye!")
            break

        if choice == "1":
            ideal_gas_law_solver()
        elif choice == "2":
            reynolds_number_solver()
        elif choice == "3":
            print("Exiting tool. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
