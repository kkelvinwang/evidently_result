import os
folder = r'C:\Users\kkelv\Downloads'
file = 'daily_14.json.gz'
import pandas as pd
import gzip
import json
data = []
file_path = os.path.join(folder, file)
with gzip.open(file_path, 'rt', encoding='utf-8') as f:
    for line in f:
        data.append(json.loads(line))

import pandas as pd

#data = pd.read_json(file_path)
cities = set()
countries = {}
count = 0
df = pd.DataFrame(columns = ['city','country','date', 'avg_temp'])
df2 = pd.DataFrame(columns = ['city', 'country','date', 'temp_min','temp_max', 'humidity','weather_description'])
for d in data:
    if 'city' in d:
        cities.add(d['city']['id'])
        c = d['city']['country']
        if c not in countries:
            countries[c] = set()
        countries[c].add(d['city']['id'])
        
        res = []
        for i in d['data']:
            res.append(i['temp'])
        avg_temp = (sum([i['min'] for i in res]) + sum([i['max'] for i in res]))/len(res)
        row = d['city']['name'], d['city']['country'], d['time'], avg_temp
        df.loc[len(df),] = row
        count +=1
        if d['city']['name'] == 'San Francisco':
            for i in d['data']:
                row = d['city']['name'], d['city']['country'], d['time'], i['temp']['min'], i['temp']['max'],i['humidity'], i['weather'][0]['description']
            df2.loc[len(df2),] = row

print(f'rows is {count}')
print(f'cities {len(cities)}')

print(f'countries {len(countries)}')

country_cities = [(k, len(v)) for k, v in countries]
country_cities.sort(key = lambda x:x[1], reverse=True)
print(country_cities[0:10])

df = df.groupby(['city','country']).mean()[['avg_temp']].sort_values('avg_temp').reset_index()
hottest = df.tail(10)['city'].values
print(hottest)

print(df2)