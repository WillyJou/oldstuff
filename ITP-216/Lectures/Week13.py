#pandas
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
'''
Series: a 1D ndarray with some extra functionality
DataFrame: a 2D table made up of a colleciton of Series. A dict-like object. A dict of string key names 
list(Series) values
think series is a column in a spreadsheet and a dataframe is the spreadsheet


'''

pd_ser = pd.Series(np.random.rand(10), name='randoms')
pd_ser = pd_ser.rename('random floats')
'''
Accessible attributes of Series
pd_ser.axes
pd_ser.dtype
pd_ser.empty
pd_ser.ndim
pd_ser.size
pd_ser.values # returns an ndarray of the values
'''
# print(pd_ser.head(4)) # prints first 4 rows
# print(pd_ser.tail(4)) # prints last 4 rows
# print(pd_ser)
#
# df = pd.DataFrame({"name": ["patrick", "gary", "sandy"],
#                    "age": (33, 24, 29),
#                    "height (cm)": pd.Series([23, 45, 17])})
'''
you can also access the axes, ndim, shape, and columns of a dataframe
df.axes, df.ndim, df.shape, list(df.columns)
'''
# df['column name'] will return the column with that name
# df.iloc[label or index]: to return specific item
# print(df.iloc[1])

# ser = pd.Series(np.random.rand(10)*10)
# ser = ser.astype('int') # turns the floats into ints, can change data types, but may lead to loss in precision
# print(ser)

df = pd.read_csv('penguins.csv')
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.width', 200)
# print(df.head()) # prints the first 5 rows
# print(df.describe()) # prints some basic statistical data for each column (count, mean, std, min, quartiles, max)
# print(df.info()) # prints some info about the data set
# df.dropna(inplace=True) # this drops all of the NaNs, drops all the empty data rows, must include the inplace=True to do inplace changes
# # sometimes you want inplace to be memory efficient, other times you want to compare to the original so you make a copy. this gets rid of the ENTIRE row
# # if there is a NaN in that row. Unless you use ignore_index param to ignore a certain column
# # df['flipper_length_mm'] = df['flipper_length_mm'].astype('int8') # here we are decreasing the bits from 64 to 8 which is efficient for large data sets
# # print(df.info())
# df['body_mass_g'] = df['body_mass_g'].div(1000) # divides all of the values in the body mass index column by 1000 useful for converting units
#
# print(df.notnull())
#

#conditions/filtering

# new_dataframe = df[df['body_mass_g']> 5000]
# or
# new_dataframe = df.query('body_mass_g> 5000')
# print(new_dataframe)

# adelie = df[df['species']=='Adelie']
# chinstrap = df[df['species']=='Chinstrap']
# gentoo = df[df['species']=='Gentoo']
#
fig, ax = plt.subplots(1,1)
# ax.scatter(x = adelie['flipper_length_mm'],
#            y = adelie['bill_length_mm'], label='Adelie') #label kwarg is important for legend
#
# ax.scatter(x = chinstrap['flipper_length_mm'],
#            y = chinstrap['bill_length_mm'], label='Chinstrap')
#
# ax.scatter(x = gentoo['flipper_length_mm'],
#            y = gentoo['bill_length_mm'], label='Gentoo')

# you can do everything we just did above by doing df.groupby(column)
species_list = df['species'].unique()
df_grouped = df.groupby('species')
index = 0
for species in species_list:
    df_group = df_grouped.get_group(species)
    ax.scatter(x=df_group['flipper_length_mm'],
               y=df_group['bill_length_mm'],
               label=species)
    index += 1

ax.legend() # keys of label kwarg
ax.set(title = 'Bill length in mm vs. Flipper length in mm')

plt.show()

print(df['species'].unique()) # prints out all the unique species

#other functions that can be performed on columns
'''
.add() addition
.sub() subtraction
.mul() multiplication
.div() division
.truediv() true division
.floordiv() integer division
.mod() modulo
.pow() power
.median()
.mode()
.mean()
.std()
'''