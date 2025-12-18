# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# HW 13
# Description: using pandas, matplotlib, and numpy to graph weather information
# from a csv file

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def main():
    # reading in the dataset
    df = pd.read_csv("weather.csv")
    pd.set_option('display.max_columns', None)
    pd.set_option('display.max_rows', None)
    pd.set_option('display.width', 200)

    # removing rows of data where the observed temp is null
    df = df[df["TOBS"].notnull()]


    # making a column for year: allows us to easily get the last 10 years
    df["YEAR"] = df["DATE"].str[0:4]
    years_list = list(df["YEAR"].unique()) # making a list of all the unique year values

    # making a column for month: allows us to group by month
    df["MONTH_DAY"] = df["DATE"].str[-5:]
    df = df[df['MONTH_DAY'] != '02-29']  # drop leap years
    month_days_list = list(df["MONTH_DAY"].unique()) # making a list of all the unique month_day values
    # making a list of unique first days of the months for the x ticks
    first_of_month = [month_day for month_day in month_days_list if month_day[-2:]=='01'] # list comprehension to make a list of all the first day of the months
    df.sort_values(inplace=True, by='MONTH_DAY')
    print(df[['DATE', 'YEAR', 'MONTH_DAY', 'TOBS']])

    # list of months to label the x-axis of both graphs
    month_list = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

    # creating the figure and subplots
    fig, ax = plt.subplots(2, 1)
    fig.suptitle("Yearly climatological data for Seattle from 2019-2022") # titling the figure

    df_grouped = df.groupby('YEAR') # grouping the dataframe by year
    # for loop to graph each year's daily temperatures on the first subplot
    for year in years_list:
        df_group = df_grouped.get_group(year)
        ax[0].plot(df_group['MONTH_DAY'], df_group["TOBS"],
                   label=year,
                   alpha=.5)
        # setting the title, x axis label, and y axis label for the first subplot
        ax[0].set(title='Temperatures Over the Past 3 Years (2019-2022)',
                  xlabel='Month',
                  ylabel='temp (F)')

    last_full_year_df = df[df['YEAR']==years_list[2]] # making a new dataframe for 2021 data
    last_full_year_df = last_full_year_df.drop_duplicates(subset=['MONTH_DAY']) # dropping duplicates
    historical_years_df = df[df['YEAR']!=years_list[2]] # making a new dataframe for all the years that are not 2021
    last_full_year_temps = list(last_full_year_df['TOBS']) # making a list of the 2021 daily temps
    historical_avg_temps = [] # empty list to store historical average temps
    historical_grouped = historical_years_df.groupby('MONTH_DAY') # grouping the historical years data by month_day
    # looping through each day and taking the average temperatures from all the years (excluding 2021), and appending it to the empty list
    for month_day in month_days_list:
        avg_temp = historical_grouped.get_group(month_day)['TOBS'].mean()
        historical_avg_temps.append(avg_temp)

    # graphing the historical average temps on the second subplot
    ax[1].bar(month_days_list, historical_avg_temps,
              width=1,
              color='blue',
              label='Historical Average ')
    # graphing 2021 daily temps on the second subplot
    ax[1].bar(month_days_list, last_full_year_temps,
              width=1,
              color='purple',
              label=years_list[2])

    # setting the title, x axis label, and y axis label for the second subplot
    ax[1].set(title=f'Comparing {years_list[2]} and historical averages',
              xlabel='Month',
              ylabel='temp (F)')

    # setting the x axis ticks to be the first of every month and labeling those ticks as the months lists
    ax[0].set_xticks(first_of_month)
    ax[0].set_xticklabels(month_list)
    # setting the y axis ticks as 0-100 with increments of 50
    ax[0].set_yticks(np.arange(0, 101, 50))
    # creating a legend on the upper right of the plot
    ax[0].legend(loc='upper right')
    # creating a grid
    ax[0].grid(True, alpha=0.5)

    # setting the x axis ticks to be the first of every month and labeling those ticks as the months lists
    ax[1].set_xticks(first_of_month)
    ax[1].set_xticklabels(month_list)
    # setting the y axis ticks as 0-100 with increments of 25
    ax[1].set_yticks(np.arange(0,99,25))
    # creating a legend on the upper left of the plot
    ax[1].legend(loc='upper left')
    # creating a grid
    ax[1].grid(True, alpha=0.5)

    fig.tight_layout()
    plt.show()

if __name__ == '__main__':
    main()

