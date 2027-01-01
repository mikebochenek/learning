#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Mar 10 12:58:29 2024
pip install calmap <- https://pythonhosted.org/calmap/
pip install july   <- https://stackoverflow.com/questions/32485907/matplotlib-and-numpy-create-a-calendar-heatmap
@author: mike
"""
import numpy as np
import pandas as pd
import platform
from datetime import datetime
import platform

startTime = datetime.now()
"""
filename = 'C:\\Users\\User\\ownCloud\\Documents\\fitness\\fitness_2026_01_17.csv'
# filename = '/home/mike/Documents/code/learning/data_csv/fitness_latest.csv'
df = pd.read_csv(filename)
"""

# outfilename = '/home/mike/ownCloud/Documents/fitness/fitness_latest.png'
outPath = 'C:\\Users\\User\\ownCloud\\Documents\\fitness\\'
if ('Windows' != platform.system()):
    outPath = '/tmp/'

outfilename = outPath + 'fitness_latest.png'
import configparser # https://stackoverflow.com/questions/3595363/properties-file-in-python-similar-to-java-properties
config = configparser.RawConfigParser()
config.read('secrets.txt')
fitnessurl = config.get('urls', 'fitness_url')

from gen_ai.claude_says7_google_sheets_reader import read_google_sheet
df = read_google_sheet(fitnessurl)

""" example #1 
np.random.seed(sum(map(ord, 'calmap')))
all_days = pd.date_range('1/15/2014', periods=700, freq='D')
days = np.random.choice(all_days, 500)
events = pd.Series(np.random.randn(len(days)), index=days)
#calmap.yearplot(events, year=2015)
"""

# example #2  https://stackoverflow.com/questions/32485907/matplotlib-and-numpy-create-a-calendar-heatmap
import july
from july.utils import date_range
dates = date_range("2027-01-01", "2027-12-31")
data = np.random.randint(0, 1, len(dates))

# events = pd.to_datetime(df.head(8).get('date'),format="%d.%m.%Y")
types = ['','biking', 'swimming','running','football', 'basketball']
start = datetime.strptime('01.01.2027', "%d.%m.%Y")

count2024=0
count2025=0
count2026=0
count2027=0

for d in df.iterrows(): # it ain't pretty, but does the job 
    date = d[1].iloc[2]  # d[1][2]
    if (isinstance(date, str) and ('2024' in date)):
        count2024 += 1

    if (isinstance(date, str) and ('2025' in date)):
        count2025 += 1

    if (isinstance(date, str) and ('2026' in date)):
        count2026 += 1

    if (isinstance(date, str) and ('2027' in date)):
        count2027 += 1

        dObj = datetime.strptime(date, "%d.%m.%Y")
        diff = dObj - start 
        idx = types.index(d[1].iloc[4]) if d[1].iloc[4] in types else 1 # default empty to easy (biking) https://claude.ai/chat/dc7f2b9d-4631-43d7-91cf-36dde1c455f7
        data[diff.days] = idx
        #print('date', dObj, type(date), d[1][4], diff.days, idx)

july.heatmap(dates, data, title='Fitness Activity', cmap="github") #cmap="golden")

import matplotlib.pyplot as plt
plt.savefig(outfilename)

week_of_year = datetime.now().isocalendar().week


df.loc[df['excercises completed'] != '', 'excercises completed'] = ''
#print(df['excercises completed'].to_string(index=False))  #check that we cleared sensitive data! 

import sys
if len(sys.argv) > 1 and sys.argv[1] == "--pickle":
    import pickle
    with open("../data_csv/fitness.pickle" , "wb") as outfile:
        pickle.dump(df, outfile)
        print (f"\tPickle file saved to ../data_csv/fitness.pickle")

print ('\t', datetime.now(), '2026:', count2026, '2025:', count2025, '2024:', count2024, 'total fitness entries:', len(df), 
    ' - 2024 avg:', round((count2024*1.0/(52-7)), 2), '2025 avg:', round((count2025*1.0/(52)), 2),
    '2026 avg:', round((count2026*1.0/(52)), 2),
    '2027 avg:', round((count2027*1.0/(52-week_of_year)), 2),
    '\n\t', int((datetime.now() - startTime).total_seconds() * 1000), 
    'ms expired, on', platform.system(), platform.release(), 'created:', outfilename)
# min 2024 1,Thursday,15.02.2024,,running (a.k.a. where it all started - week #7)

# --------

outfilename = outPath + 'lifting_latest.png'

df = read_google_sheet(fitnessurl, 1)  # but wait, it always reads the first sheet!! 
df["date"] = pd.to_datetime(df["date"], format="%d.%m.%Y", errors="coerce")
df["sum"] = pd.to_numeric(df["sum"], errors="coerce").fillna(0)

valid_dates = df["date"].dropna()
if valid_dates.empty:
    raise ValueError(f"No valid dates found in {filename}")

year = int(valid_dates.dt.year.max())
dates = date_range(f"{year}-01-01", f"{year}-12-31")
data = np.zeros(len(dates), dtype=int)
year_start = datetime(year, 1, 1)

total = 0
for _, row in df.dropna(subset=["date"]).iterrows():
    date = row["date"].to_pydatetime()
    total += int(row["sum"])
    if date.year == year: # and year == 2027:
        v = int(row["sum"])
        if v < 4:
            v = 3
        if v > 8:
            v = 8
        v = v / 2
        if year == 2027:
            data[(date - year_start).days] += v


july.heatmap(dates, data, title="Fitness Lifting", cmap="golden")
plt.savefig(outfilename)

if len(sys.argv) > 1 and sys.argv[1] == "--pickle":
    import pickle
    with open("../data_csv/lifting.pickle" , "wb") as outfile:
        pickle.dump(df, outfile)
        print (f"\tPickle file saved to ../data_csv/lifting.pickle")


expired2 = int((datetime.now() - startTime).total_seconds() * 1000)
print (f"\t#lifting-proudly:  {total/len(valid_dates):.2f} avg - {len(valid_dates)} days - heatmap saved to {outfilename} - {expired2} ms" )