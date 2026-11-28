"""Constants, water properties and Nusselt correlations for the Chapter 9 reduction.

Water: the reference study's polynomials in temperature (Alhulaifi, 2025, Eqs. 5 to 8), T in K, as Chapter 4
Section 4.6 cites them. They are the same four lines as in the campaign's property module
(WINDOWS_CFD_PACKAGE_V4/scripts/04_PROPERTY_CALCULATOR_CORRECTED.py, functions rho_water, cp_water, mu_water,
k_water); run_tests.py checks the two agree whenever that file is on disk.
Geometry: Chapter 4, DATA_REDUCTION_EQUATIONS.md Section 1.
"""
import math

D_I, D_O, L, K_CU = 0.014, 0.016, 1.8, 385.0
A_I = math.pi * D_I * L
A_O = math.pi * D_O * L
R_WALL = math.log(D_O / D_I) / (2 * math.pi * K_CU * L)   # K/W, 3.067e-5
T_ABS = 273.15


def rho_w(T_C):
    T = T_C + T_ABS
    return -3.0e-3 * T ** 2 + 1.505 * T + 816.781            # kg/m3, Eq. 5


def cp_w(T_C):
    T = T_C + T_ABS
    return -4.63e-5 * T ** 3 + 0.0552 * T ** 2 - 20.86 * T + 6719.637   # J/kg K, Eq. 6


def mu_w(T_C):
    T = T_C + T_ABS
    return 2.414e-5 * 10.0 ** (247.8 / (T - 140.0))          # Pa s, Eq. 7


def k_w(T_C):
    x = (T_C + T_ABS) / 298.15
    return 0.6067 * (-1.26523 + 3.704 * x - 1.43955 * x ** 2)   # W/m K, Eq. 8


def boiling_point(P_kPa):
    """T_B of Equation (4.4): 100 C plus 0.282 K per kPa above 101.325 kPa."""
    return 100.0 + 0.282 * (P_kPa - 101.325)


def lam_param(mdot, cp, k):
    """Lambda = Re Pr D/L = 4 mdot cp / (pi k L); the reference study's parameter, written lambda."""
    return 4.0 * mdot * cp / (math.pi * k * L)


def nu_printed(lam):
    """Nu = 1.86 lambda^0.33, the form printed by the reference study (Alhulaifi, 2025, Eq. 19); named in Section 4.11."""
    return 1.86 * lam ** 0.33


def nu_hausen(lam):
    """Hausen, beside the printed form (Section 4.11)."""
    return 3.66 + 0.0668 * lam / (1.0 + 0.04 * lam ** (2.0 / 3.0))
