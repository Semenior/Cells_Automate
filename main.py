import math
import numpy as np
import random
import matplotlib.pyplot as plt

mass = []

class Floor:

    def __init__(self, beta, gamma, time, width, height):
        self.beta = beta
        self.gamma = gamma
        self.time = time
        self.width = width
        self.height = height
        self.left = 100
        self.top = 100
        self.cell_size = 50
        self.mass_S, self.mass_I, self.mass_R = [], [], []
        self.mass_time = [i for i in range(time)]
        self.yestr_floor = []

        self.mass_in = []
        self.mass_out = []

        with open('input.txt', 'r') as input_file:
            for line in input_file.readlines():
                self.mass_in.append(float(line.rstrip()))

        self.today_floor = [[0 for _ in range(10)] for _ in range(10)]
        n = len(self.today_floor)
        m = len(self.today_floor[0])
        count = 5
        while count != 0:
            ind1 = random.randint(0, n - 1)
            ind2 = random.randint(0, m - 1)
            if self.today_floor[ind1][ind2] != 1:
                self.today_floor[ind1][ind2] = 1
                count -= 1
            else:
                continue


    def full_move(self):
        for _ in range(self.time):
            self.save_cnt()
            for lst in self.today_floor:
                self.yestr_floor.append((lst.copy()))

            for x in range(self.width):
                flag = False
                for y in range(self.height):
                    for i in range(-1, 2):
                        for j in range(-1, 2):
                            if i == 0 and j == 0:
                                continue

                            neighbor_x = (x + i + self.width) % self.width
                            neighbor_y = (y + j + self.height) % self.height

                            if flag == False:
                                if self.today_floor[neighbor_x][neighbor_y] == 1 and self.today_floor[x][y] == 0:
                                    if random.random() <= self.beta:
                                        self.today_floor[x][y] = 1
                                        flag = False
                                elif self.today_floor[x][y] == 1:
                                    if random.random() <= self.gamma:
                                        self.today_floor[x][y] = 2

    def save_cnt(self):
        count_I, count_R, count_S = 0, 0, 0
        for x in range(self.width):
            for y in range(self.height):
                if self.today_floor[x][y] == 0:
                    count_S += 1
                elif self.today_floor[x][y] == 1:
                    count_I += 1
                else:
                    count_R += 1

        self.mass_S.append(count_S)
        self.mass_I.append(count_I)
        self.mass_R.append(count_R)
            
        self.mass_out = self.mass_I.copy()

        with open("output.txt", "w") as f:
            for i in self.mass_I:
                f.write(f'{i}\n')

    def get_answer(self):
        squared_diffs = [(x - y)**2 for x, y in zip(self.mass_in, self.mass_out)]

        mean_squared = sum(squared_diffs) / len(self.mass_in)

        return math.sqrt(mean_squared)



def start_main(betta, gamma):
    answers = []
    cnt_step = 10
    for _ in range(cnt_step + 1):
        floor = Floor(betta, gamma, 600, 10, 10)
        answers.append(floor.get_answer())

    return sum(answers) / cnt_step

