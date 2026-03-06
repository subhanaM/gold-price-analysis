import numpy as ny
import pandas as pd
import matplotlib.pyplot as mtp


class GoldAnalysis:

    def __init__(self, file):
        self.file = file
        self.data = None
        self.array1 = None
        self.array2 = None

    def read_data(self):
        self.data = pd.read_csv(self.file)

    def process_data(self):
        group = self.data.groupby('Year')['High'].mean()
        self.array1 = ny.array(group.index)
        self.array2 = ny.array(group.values)

    def plot_graph(self):

        xfont = {
            'family': 'sans-serif',
            'size': 13,
            'color': 'green',
            'style': 'italic',
            'weight': 'bold'
        }

        yfont = {
            'family': 'serif',
            'size': 13,
            'color': 'blue',
            'style': 'italic',
            'weight': 'bold'
        }

        Titlefont = {
            'family': 'serif',
            'size': 13,
            'color': 'red',
            'style': 'italic',
            'weight': 'bold'
        }

        colour = ['Blue', 'Red', 'green', 'yellow']

        mtp.ylabel('rate of gold', fontdict=xfont)
        mtp.xlabel('year', fontdict=yfont)
        mtp.title('average gold ratio', fontdict=Titlefont)

        mtp.bar(self.array1, self.array2, color=colour)

        # mtp.plot(self.array1, self.array2)
        # mtp.scatter(self.array1, self.array2)
        # mtp.grid()

        mtp.show()


# Main Program
obj = GoldAnalysis("gold.csv")
obj.read_data()
obj.process_data()
obj.plot_graph()
