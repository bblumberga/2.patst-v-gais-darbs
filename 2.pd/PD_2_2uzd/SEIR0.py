import numpy as np
import matplotlib.pyplot as plt
from ODESolver import RungeKutta4, ODESolver


class SEIR0:
    def __init__(
        self, beta=0.33, r_ia=0.1, r_e2=1.25, lmbda_1=0.33, lmbda_2=0.5, p_a=0.4, mu=0.2
    ):

        self.beta = beta
        self.r_ia = r_ia
        self.r_e2 = r_e2
        self.lmbda_1 = lmbda_1
        self.lmbda_2 = lmbda_2
        self.p_a = p_a
        self.mu = mu

    def __call__(self, t, u):
        beta = self.beta
        r_ia = self.r_ia
        r_e2 = self.r_e2
        lmbda_1 = self.lmbda_1
        lmbda_2 = self.lmbda_2
        p_a = self.p_a
        mu = self.mu

        S, E1, E2, I, Ia, R = u
        N = sum(u)
        dS = -beta * S * I / N - r_ia * beta * S * Ia / N - r_e2 * beta * S * E2 / N
        dE1 = (
            beta * S * I / N
            + r_ia * beta * S * Ia / N
            + r_e2 * beta * S * E2 / N
            - lmbda_1 * E1
        )
        dE2 = lmbda_1 * (1 - p_a) * E1 - lmbda_2 * E2
        dI = lmbda_2 * E2 - mu * I
        dIa = lmbda_1 * p_a * E1 - mu * Ia
        dR = mu * (I + Ia)
        return [dS, dE1, dE2, dI, dIa, dR]
    


def test_SEIR0():

    expected_du = [-0.12925, -0.20075, -0.302, 0.3, -0.068, 0.4]
    model= SEIR0()
    t=0
    u=[1,1,1,1,1,1]
    du=model(t, u)
    assert np.allclose(du, expected_du, atol=1e-10)




def solve_SEIR(model: SEIR0, T, N, S_0, E2_0):
    t_limits = (0, T)   #definēts t sākuma un t beigu
    u0 = [S_0, 0, E2_0, 0, 0, 0]  #definēti sākuma nosacījumi 
    solver = RungeKutta4(model) #tiek izveidots solver, kas ar RungeKutta4 un iepriekš definēto modeli spēs atrisināt DV sistēmu
    solver.set_initial_condition(u0) #ODESolver.py ir izveidota funkcija set_initial_condition(self, u0) kuru var izmantot DV sistēmas atrisināšanai ar prasītajiem sākuma nosacījumiem
    t, u = solver.solve(t_limits, N) #caur .solve() un iepriekš definētā solver tiek atrisināts DV.  informācija ņemta no:(https://docs.sympy.org/latest/modules/solvers/solvers.html)

    return t, u






def plot_SEIR(t, u):
    plt.figure()
    plt.plot(t, u[:, 0], label='S(t)')      #objektā SEIRO funkcijā __call__(self, t, u) tiek atgrieztas masīvu vērtības, kas tiek izmantotas kā mainīge
    plt.plot(t, u[:, 3], label='I(t)')
    plt.plot(t, u[:, 4], label='Ia(t)')
    plt.plot(t, u[:, 5], label='R(t)')

    plt.xlabel("time days")
    plt.ylabel("people in each category")
    plt.title("Solution of the SEEIIR model")
    plt.legend()
    plt.grid()
    plt.show()





if __name__ == "__main__":
    model = SEIR0(beta = 0.4)
    t, u= solve_SEIR(model, 200, 400, 5.5e6, 100)
    plot_SEIR(t, u)





