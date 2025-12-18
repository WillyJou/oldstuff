# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# Lab 13
# Description: using pandas and matplotlib to recreate a graph
# of a data set

import matplotlib.pyplot as plt
import pandas as pd

'''
establishing the data frame through the csv file
'''
df = pd.read_csv("/Labs/Lab13/ITP_216_L13_Jou_William/penguins.csv")
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.width', 200)

fig, ax = plt.subplots(1, 1)
ax.set(title='Bill Length vs Flipper Length in mm by species')

'''
grouping the unique species, then running a for loop to graph each 
specific species
'''

species_list = df['species'].unique()
df_grouped = df.groupby('species')
for species in species_list:
    df_group = df_grouped.get_group(species)
    ax.hist(df_group['flipper_length_mm'],
            label=species,
            alpha=0.5,
            bins=20)

ax.legend()
plt.xlabel('Flipper Length (mm)')
plt.ylabel('Frequency')
plt.show()

