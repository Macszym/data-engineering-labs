#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np
import re


# # Exercise 1: Load the file

# In[2]:


df1 = pd.read_csv('proj2_data.csv', sep=None, engine='python', decimal='.')
df2 = pd.read_csv('proj2_data.csv', sep=None, engine='python', decimal=',')

for column in df1:
    if df1[column].dtype != np.float64 and df2[column].dtype == np.float64:
        df1[column] = df2[column]

df = df1


# In[3]:


df.to_pickle('proj2_ex01.pkl')


# # Exercise 2: Value scale

# In[4]:


scale_list = []

with open('proj2_scale.txt') as f:
  for line in f:
    scale_list.append(line.strip())


# In[5]:


print(scale_list)


# In[6]:


scale_dict = {value: i+1 for i, value in enumerate(scale_list)}


# In[7]:


df_2 = df.copy()


# In[8]:


for col in df_2.columns:
    if df_2[col].dropna().apply(lambda x: x in scale_list).all():
        df_2[col] = df_2[col].map(scale_dict)


# In[9]:


df_2.to_pickle('proj2_ex02.pkl')


# # Exercise 3: Categories

# In[10]:


df_3 = df.copy()


# In[11]:


for col in df_3.columns:
    if df_3[col].dropna().apply(lambda x: x in scale_list).all():
        df_3[col] = pd.Categorical(df_3[col], categories=scale_list)


# In[12]:


df_3.language


# In[13]:


df_3.to_pickle('proj2_ex03.pkl')


# # Exercise 4: Number extraction

# In[14]:


df_4 = pd.DataFrame()


# In[15]:


for col in df.columns:

    if pd.api.types.is_numeric_dtype(df[col]):
        continue

    numbers = []
    for val in df[col]:

        if pd.isna(val):
            extracted_numbers.append(np.nan)
            continue

        matches = re.findall(r'-?\d+(?:[.,]\d+)?', val)
        if matches:
            number_str = matches[0]
            number_str = number_str.replace(',', '.')
            numbers.append(float(number_str))
        else:
            numbers.append(np.nan)

    if any(not pd.isna(number) for number in numbers):
        df_4[col] = numbers    


# In[16]:


df_4


# In[17]:


df_4.to_pickle('proj2_ex04.pkl')


# # Exercise 5: One-hot encoding

# In[18]:


i = 0

for col in df.columns:

    if pd.api.types.is_numeric_dtype(df[col]):
        continue

    unique_values = df[col].dropna().unique()

    if (len(unique_values) <= 10 and
        all(re.match(r'^[a-z]+$', val) for val in unique_values) and
        all(val not in scale_list for val in unique_values)):

        i += 1
        pd.get_dummies(df[col]).to_pickle(f'proj2_ex05_{i}.pkl')

