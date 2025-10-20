from main import start_main
import pandas as pd


matrix = []
mass_betta = []
mass_gamma = []
BETTA_LEFT = 0.01
BETTA_RIGHT = 0.051
BETTA_STEP = 0.001

GAMMA_LEFT = 0.001
GAMMA_RIGHT = 0.003
GAMMA_STEP = 0.0001


betta = BETTA_LEFT
while betta <= BETTA_RIGHT:
    gamma = GAMMA_LEFT
    matrix.append([])

    while gamma <= GAMMA_RIGHT:
        ans = start_main(betta, gamma)
        print(ans)
        matrix[-1].append(ans)
        gamma += GAMMA_STEP
    
    betta += BETTA_STEP

betta = BETTA_LEFT
while betta <= BETTA_RIGHT:
    mass_betta.append(betta)
    betta += BETTA_STEP

gamma = GAMMA_LEFT
while gamma <= GAMMA_RIGHT:
    mass_gamma.append(gamma)
    gamma += GAMMA_STEP



df = pd.DataFrame(matrix, index=mass_betta, columns=mass_gamma)

# Сохраняем таблицу в Excel-файл
df.to_excel("gamma0.02.xlsx")