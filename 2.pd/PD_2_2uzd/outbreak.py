from SEIR import SEIR, solve_SEIR, plot_SEIR
from ODESolver import RungeKutta4

def beta(t):
    if t <= 100:
        beta=0.4
    elif t>100:
        beta= 0.083
    return beta



if __name__ == "__main__":
    model = SEIR(beta)
    t, u = solve_SEIR(model, T = 200, N = 400,
    S_0 = 5.5e6, E2_0 = 100)
    plot_SEIR(t,u)



