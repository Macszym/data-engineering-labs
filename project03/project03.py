#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np
import pickle
import csv
import json


# # Exercise 1: Load data

# In[2]:


df_1 = pd.read_json('proj3_data1.json')
df_2 = pd.read_json('proj3_data2.json')
df_3 = pd.read_json('proj3_data3.json')


# In[3]:


df = pd.concat([df_1, df_2, df_3], ignore_index=True)


# In[4]:


df.to_json('proj3_ex01_all_data.json')


# # Exercise 2: Missing values

# In[5]:


missing_dict = dict()

for col in df.columns:
    n_missing = df[col].isna().sum()
    if n_missing > 0:
        missing_dict[col] = n_missing


# In[6]:


missing_dict


# In[7]:


with open('proj3_ex02_no_nulls.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    for key, value in missing_dict.items():
        writer.writerow([key, value])   


# # Exercise 3: Applying functions

# In[8]:


with open('proj3_params.json', 'r') as f:
    params = json.load(f)


# In[9]:


df['description'] = df[params['concat_columns']].apply(lambda row: ' '.join(row), axis=1)


# In[10]:


df.to_json('proj3_ex03_descriptions.json')


# # Exercise 4: Joining datasets

# In[11]:


df_more = pd.read_json('proj3_more_data.json')


# In[12]:


df = df.merge(df_more, how='left', on=params['join_column'])


# In[13]:


df.to_json('proj3_ex04_joined.json')


# # Exercise 5: Iterating over DataFrames

# In[14]:


for _, row in df.iterrows():
    description = row['description']
    file_description = description.lower().replace(' ', '_')
    filename = f'proj3_ex05_{file_description}.json'

    record = row.drop('description')

    record.to_json(filename)


# In[15]:


for _, row in df.iterrows():
    description = row['description']
    file_description = description.lower().replace(' ', '_')
    filename = f"proj3_ex05_int_{file_description}.json"

    record = row.drop('description')

    for col in params['int_columns']:
        if pd.notna(record[col]):
            record[col] = int(record[col])

    for col in record.index:
        if pd.isna(record[col]):
            record[col] = None

    record.to_json(filename)


# # Exercise 6: Aggregation

# In[16]:


aggregation_dict = {}

for col, fun in params['aggregations']:
    aggregation_dict[f'{fun}_{col}'] = df[col].aggregate(fun)


# In[17]:


with open('proj3_ex06_aggregations.json', 'w') as f:
    json.dump(aggregation_dict, f)


# # Exercise 7: Grouping

# In[18]:


df_7 = df.groupby(params['grouping_column']).filter(lambda x: len(x) > 1).groupby(params['grouping_column']).mean(numeric_only=True)


# In[19]:


df_7.to_csv('proj3_ex07_groups.csv')


# # Exercise 8: Reshaping data

# ## Pivoting

# In[20]:


df_8_pivot = pd.pivot_table(df, index=params['pivot_index'],
                        columns=params['pivot_columns'],
                        values=params['pivot_values'],
                        aggfunc='max'
)


# In[21]:


df_8_pivot.to_pickle('proj3_ex08_pivot.pkl')


# ## Melting

# In[22]:


df_8_melt = pd.melt(df, id_vars=params['id_vars'])


# In[23]:


df_8_melt.to_csv('proj3_ex08_melt.csv', index=False)


# ## Statistics

# In[24]:


df_8_stats = pd.read_csv('proj3_statistics.csv')


# In[25]:


grouping_var = df_8_stats.columns[0]
columns = df_8_stats.columns[1:]


# In[26]:


tuples = []
prefixes = set()
data = []

for _, row in df_8_stats.iterrows():
    group = row[grouping_var]

    for col in columns:
        if '_' in col:
            prefix, suffix = col.split('_', 1)
            prefixes.add(prefix)
            idx_tuple = (group, int(suffix))

            if idx_tuple not in tuples:
                tuples.append(idx_tuple)

            data.append((idx_tuple, prefix, row[col]))


result_dict = {prefix: {} for prefix in prefixes}

for idx_tuple, prefix, value in data:
    if idx_tuple not in result_dict[prefix]:
        result_dict[prefix][idx_tuple] = value

df_result = pd.DataFrame(result_dict)

df_result.index = pd.MultiIndex.from_tuples(tuples, names=[grouping_var, 'year'])

df_result.to_pickle('proj3_ex08_stats.pkl')


# In[27]:


df_result

