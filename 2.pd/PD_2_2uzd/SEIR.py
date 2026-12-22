from SEIR0 import SEIR0, solve_SEIR
from ODESolver import RungeKutta4
import numpy as np
import matplotlib.pyplot as plt


class SEIR(SEIR0):
        def __init__(
                self, beta=0.33, r_ia=0.1, r_e2=1.25, lmbda_1=0.33, lmbda_2=0.5, p_a=0.4, mu=0.2
            ):
        
                if isinstance(beta, (float, int)): # is it a number?
                    self.beta_function = lambda t: beta # wrap as function
                elif callable(beta):
                    self.beta_function = beta
                else:
                    raise TypeError("beta jābūt skailim vai funkcijai")    
                super().__init__(self.beta_function(0), r_ia, r_e2, lmbda_1, lmbda_2, p_a, mu)

                
        def __call__(self, t, u ):
            self.beta= self.beta_function(t)
            return super().__call__(t, u)     # tiek izmantota super() klase, kas atgriež rezultātu no paren klases(SEIRO). Informācija ņemta no saites- https://stackoverflow.com/questions/44725483/what-exactly-does-super-return-in-python-3
             


def test_SEIR_beta_const():
    expected_du = [-0.12925, -0.20075, -0.302, 0.3, -0.068, 0.4]  #tādi pati pārbaude kā 1.uzd pie konstantām beta vērtībām
    model= SEIR()
    t=0
    u=[1,1,1,1,1,1]
    du=model(t, u)
    assert np.allclose(du, expected_du, atol=1e-10)


def test_SEIR_beta_var():
    def betafunk(t):   #definēta funcija, kurā beta ir lineāra
         return 1+t
    
    model = SEIR(beta=betafunk)
    u=[1,1,1,1,1,1]
    du1= model(0, u)
    du2= model(1, u)
    expected_du1 = [                #expected vērtības tika apreiķinatas izmantojot SEIRO klasē definētajiem DV 
        -0.39166666666666666,
        0.06166666666666665,
        -0.302,
        0.3,
        -0.068,
        0.4
    ]

    expected_du2 = [
        -0.7833333333333333,
        0.4533333333333333,
        -0.302,
        0.3,
        -0.068,
        0.4
    ]

    assert np.allclose(du1, expected_du1, atol=1e-10)
    assert np.allclose(du2, expected_du2, atol=1e-10)



def plot_SEIR(t, u, components=["S", "I", "Ia", "R"]):

    visi_nosaukumi = ["S", "E1", "E2", "I", "Ia", "R"]

    plt.figure()
    for component in components:
        i= visi_nosaukumi.index(component)  #lai samazinātu rindu skaitu tiek izmantots .index() kas atrod indeksa skaitli katram nosaukumam. Saite no kurienes ņemta informācija- https://practicaldatascience.org/notebooks/class_3/week_3/07_indices.html
        plt.plot(t, u[:, i], label=component)
    
    
    plt.xlabel("time days")
    plt.ylabel("people in each category")
    plt.title("Solution of the SEEIIR model")
    plt.legend()
    plt.grid()
    plt.show()



if __name__ == "__main__":
    test_SEIR_beta_const()
    test_SEIR_beta_var()
    model = SEIR(beta = 0.4)
    t, u = solve_SEIR(model, T = 200, N = 400,
    S_0 = 5.5e6, E2_0 = 100)
    plot_SEIR(t,u)

    I_max= max(u[:,3])        #pievienota Imax atrašana
    print("I max vērtība:", I_max)


    stacionara_aprupe= I_max*0.2
    gadijumu_skaits_kad_nepieciesams_ventilators= stacionara_aprupe* 0.05
    print("gadijumi, kad nepieciesams ventilators:", gadijumu_skaits_kad_nepieciesams_ventilators)