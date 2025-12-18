# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# Lab 12
# Description: use numpy and matplotlib to graph mathematical functions

import matplotlib.pyplot as plt
import numpy as np


def main():
    x = np.arange(-np.pi, np.pi, 0.1)
    y1 = np.sin(x)
    y2 = np.cos(x)
    y3 = np.tan(x)

    y4 = np.sinh(x)
    y5 = np.cosh(x)
    y6 = np.tanh(x)

    fig, ax = plt.subplots(2, 3)
    #sinx
    ax[0,0].plot(x, y1)
    ax[0,0].set(title='sin(x)' ,xlabel = 'x', ylabel = 'y')
    #cosx
    ax[0,1].plot(x, y2)
    ax[0,1].set(title='cos(x)', xlabel = 'x', ylabel = 'y')
    #tanx
    ax[0,2].plot(x, y3)
    ax[0,2].set(title='tan(x)', xlabel = 'x', ylabel = 'y')
    #sinh(x)
    ax[1,0].plot(x, y4)
    ax[1,0].set(title='sinh(x)', xlabel = 'x', ylabel = 'y')
    #cosh(x)
    ax[1,1].plot(x, y5)
    ax[1,1].set(title='cosh(x)', xlabel = 'x', ylabel = 'y')
    #tanh(x)
    ax[1,2].plot(x, y6)
    ax[1,2].set(title='tanh(x)', xlabel = 'x', ylabel = 'y')
    fig.tight_layout()
    plt.show()


if __name__ == '__main__':
    main()