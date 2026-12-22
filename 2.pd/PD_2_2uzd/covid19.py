from SEIR import SEIR

class SEIRimport(SEIR):
    def __init__(
                self, beta=0.33, r_ia=0.1, r_e2=1.25, lmbda_1=0.33, lmbda_2=0.5, p_a=0.4, mu=0.2, sigma=10
            ):
                self.sigma= sigma      #pievieno sigma atribūtu
                super().__init__(beta, r_ia, r_e2, lmbda_1, lmbda_2, p_a, mu)

                
    def __call__(self, t, u ):
        du = super().__call__(t, u)   #tiek definēts pirmās pakāpes DV/atvasinājums kā parent klasē esošais
        du[2] = du[2] + self.sigma    #pie trešā du locekļa(E2) pieskaitīts sigma atribūts
        return du    




if __name__ == "__main__":
    from SEIR import SEIR, solve_SEIR, plot_SEIR
    from lockdown import Beta
    beta = Beta("beta_values.txt")
    beta.plot(1000)

    model = SEIRimport(beta, sigma=10)
    t, u = solve_SEIR(model, T=1000, N=1000,
                      S_0=5.5e6, E2_0=100)
    plot_SEIR(t, u, components=["I", "Ia"])

