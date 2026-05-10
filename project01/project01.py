#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np
import json
import re


# In[2]:


df = pd.read_csv('proj1_ex01.csv')


# In[3]:


df.info()


# # Exercise 1: Column information

# In[4]:


columns_array = []


# In[5]:


for column in df:
    name = column
    missing = df[column].isna().mean()
    dtype = df[column].dtype
    if dtype == np.float64:
        dtype = "float"
    elif dtype == np.int64:
        dtype = "int"
    else:
        dtype = "other"

    col_dict = {
                'name': name,
                'missing': missing,
                'type': dtype
                }
    columns_array.append(col_dict)

df1 = pd.DataFrame(columns_array)


# In[6]:


df1


# In[7]:


df1.to_json('proj1_ex01_fields.json', orient='records')


# # Exercise 2: Value statistics

# In[8]:


df


# In[9]:


stats_dict = {}

for column in df:
    stats_dict[column] = df[column].describe().to_dict()


# In[10]:


with open("proj1_ex02_stats.json", "w") as file: 
    json.dump(stats_dict, file)


# # Exercise 3: Column names

# In[11]:


cols_dict = {}

for column in df.columns:
    new_column = re.sub(r'[^A-Za-z0-9_ ]', '', column)
    new_column = new_column.lower()
    new_column = new_column.replace(' ', '_')
    cols_dict[column] = new_column    


# In[12]:


df = df.rename(columns=cols_dict)


# In[13]:


df.to_csv('proj1_ex03_columns.csv', index=False)


# # Exercise 4: Output formats

# In[14]:


df.to_excel('proj1_ex04_excel.xlsx', index=False)


# In[15]:


df.to_json('proj1_ex04_json.json', orient='records')


# In[16]:


df.to_pickle('proj1_ex04_pickle.pkl')


# # Exercise 5: Selecting rows and columns

# In[17]:


df = pd.read_pickle('proj1_ex05.pkl')


# In[18]:


cols = df.iloc[:, 1:3]
rows = cols.loc[df.index.str.startswith('v')].fillna('')


# In[19]:


rows.to_markdown('proj1_ex05_table.md')


# # Exercise 6: Flattening data

# In[20]:


with open('proj1_ex06.json', 'r') as file:
    data = json.load(file)


# In[21]:


df = pd.json_normalize(data)


# In[22]:


df.to_pickle('proj1_ex06_pickle.pkl')

