import os
from datetime import date
import numpy as np
import matplotlib.pyplot as plt


class Beta:
    """Piecewise constant beta parameter loaded from file."""

    def __init__(self, filename):
        self.reference_date = date(2020, 2, 15)
        self.filepath = os.path.join(os.path.dirname(__file__), filename)
        self.dates= []        #sarakstos saglabātas datumu un beta vērtības
        self.beta_values= []

        self._load_beta_schedule()



    def _load_beta_schedule(self):
        with open("beta_values.txt", encoding="utf-8") as f:
                for rinda in f:
                    if not rinda or not rinda[0].isdigit():       #ja rindā nav locekļu vai nav skaitļu rindā, tad tiek izlaista rinda
                        continue

                    start, end, beta= rinda.split()    #tiek sadalītas rindas 3 esošajās daļās
                    start_date= self.str2date(start)   #no definētās str2date funkcijas tiek izveidots sākuma datums 
                    days= (start_date- self.reference_date).days     #definētas dienas kā sākuma datums-definētais sākuma datums, un lai tiktu atņemtas tikai dienas izmanto .days

                    self.dates.append(days)             #sarakstos pievieno vērtības
                    self.beta_values.append(float(beta))


    def __call__(self, t):
        beta = self.beta_values[0]    #definēta sākuma betas vērtība

        for i in range(len(self.dates)):
            if t >= self.dates[i]:      #pārbauda vai attiecīgais laika intervāls ir sācies, lai beta vērtība mainas tiešī tajā dienā kad sākas jauns intervāls 
                beta = self.beta_values[i]
            else:
                break
        return beta


    def plot(self, T):
        t = np.linspace(0, T, 1000)

        beta_vertibas = []
        for ti in t:    #izveido ciklu kas katrai t vērtībai piešķir beta vērtību, lai gan t un beta vērtībām būtu vienāds skaits
            beta = self(ti)
            beta_vertibas.append(beta)

        plt.figure()
        plt.plot(t, beta_vertibas)
        plt.xlabel("days since 15.02.2020")
        plt.ylabel("Beta")
        plt.title("piecewise constant beta(t)")
        plt.grid()
        plt.show()





    def str2date(self, date_str):
        """
        Convert a date string on the format dd.mm.yyyy
        to a datetime.date object
        """
        day, month, year = (int(n) for n in date_str.split("."))
        return date(year, month, day)


if __name__ == "__main__":
    from SEIR import SEIR, solve_SEIR, plot_SEIR

    beta = Beta("beta_values.txt")
    beta.plot(1000)

    model = SEIR(beta)
    t, u = solve_SEIR(model, T=1000, N=1000, S_0=5.5e6, E2_0=100)
    plot_SEIR(t, u, components=["I", "Ia"])
