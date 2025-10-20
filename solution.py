import matplotlib.pyplot as plt

mass = []

class SIR:

    def __init__(self, S, I, R, beta, gamma, time):
        self.S = S
        self.I = I
        self.R = R
        self.beta = beta
        self.gamma = gamma
        self.time = time
        self.N = S+I+R


    def sir(self):

        mass_time = [i for i in range(1, self.time + 1)]
        mass_S, mass_I, mass_R = [self.S], [self.I], [self.R]

        for i in range(1, self.time):
            dS = - (self.beta * mass_I[-1] * mass_S[-1]) / self.N
            dI = (self.beta * mass_I[-1] * mass_S[-1]) / self.N - self.gamma * mass_I[-1]
            dR = self.gamma * mass_I[-1]

            mass_S.append(mass_S[-1] + dS)
            mass_I.append(mass_I[-1] + dI)
            mass_R.append(mass_R[-1] + dR)
        
        with open("input.txt", "w") as f:
            mass = mass_I
            for i in mass:
                f.write(f'{i}\n')

sir = SIR(95, 5, 0, 0.1, 0.02, 600)
sir.sir()