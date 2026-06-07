import numpy as np

LINE_LENGTH = 300
R_PER_KM = 0.02
L_PER_KM = 0.001
C_PER_KM = 1.2e-8
FREQ = 50
U_NOMINAL = 500

def calculate_voltage_drop(current, power_factor, reactor_mvar=0):
    R = R_PER_KM * LINE_LENGTH
    X = 2 * np.pi * FREQ * L_PER_KM * LINE_LENGTH * 1e-3
    power_factor = np.clip(power_factor, 0, 1)  # ← düzeldilen: [0,1]
    sin_phi = np.sqrt(np.clip(1 - power_factor**2, 0, 1))  # ← düzeldilen: NaN ýok
    delta_U = current * (R * power_factor + X * sin_phi) / 1000
    return delta_U

def calculate_load_voltage(current, power_factor, reactor_mvar=0):
    power_factor = np.clip(power_factor, 0, 1)  # ← düzeldilen
    delta_U = calculate_voltage_drop(current, power_factor, reactor_mvar)
    U_load = U_NOMINAL - delta_U
    return np.clip(U_load, 450, 550)

def calculate_losses(current):
    R = R_PER_KM * LINE_LENGTH
    P_loss = 3 * current**2 * R / 1e6
    return P_loss

def calculate_powers(current, power_factor, reactor_mvar=0):
    power_factor = np.clip(power_factor, 0, 1)  # ← düzeldilen
    U_load = calculate_load_voltage(current, power_factor, reactor_mvar)
    sin_phi = np.sqrt(np.clip(1 - power_factor**2, 0, 1))  # ← düzeldilen
    P = np.sqrt(3) * U_load * current * power_factor / 1000
    Q = np.sqrt(3) * U_load * current * sin_phi / 1000 - reactor_mvar
    return P, Q  # ← ikki bahany gaýtar