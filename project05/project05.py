#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import pickle
import json
import numpy as np


# # Loading Params

# In[2]:


with open('proj5_params.json') as f:
    params = json.load(f)
    f.close()


# In[3]:


params


# # Exercise 1: Preparing time series datasets

# In[4]:


df = pd.read_csv("proj5_timeseries.csv", index_col=0)


# In[5]:


df


# In[6]:


import re


# In[7]:


df.columns = df.columns.str.lower().str.replace(r'[^a-z]', '_', regex=True)


# In[8]:


df


# In[9]:


df.index = pd.to_datetime(df.index, format = "mixed")


# In[10]:


df.index.name = re.sub(r'[^a-z]', '_', df.index.name.lower())


# In[11]:


df.index.name


# In[12]:


df = df.asfreq(params['original_frequency'])


# In[13]:


df


# In[14]:


df.to_pickle('proj5_ex01.pkl')


# #  Exercise 2: Frequency adjustment

# In[15]:


df_2 = df.asfreq(params['target_frequency'])


# In[16]:


df_2


# In[17]:


df_2.to_pickle('proj5_ex02.pkl')


# #  Exercise 3: Downsampling

# In[18]:


def fun(period):
    if period.notna().all() and len(period) == params['downsample_periods']:
        return period.sum()
    else:
        return np.nan


# In[19]:


freq = f"{params['downsample_periods']}{params['downsample_units']}"


# In[20]:


df_3 = df.copy().resample(freq).apply(fun)


# In[21]:


df_3


# In[22]:


df_3.to_pickle('proj5_ex03.pkl')


# # Exercise 4: Upsampling

# In[23]:


freq = f"{params['upsample_periods']}{params['upsample_units']}"


# In[24]:


df_4 = df.copy().resample(freq).interpolate(method=params['interpolation'], order=params['interpolation_order'])


# In[25]:


df_4


# In[26]:


original_freq = f"1{params['original_frequency']}"


# In[27]:


original_delta = pd.Timedelta(original_freq)
updated_delta  = pd.Timedelta(freq)

scale = updated_delta / original_delta
df_4 = df_4 * scale


# In[28]:


df_4


# In[29]:


df_4.to_pickle('proj5_ex04.pkl')


# # Exercise 5: Reshaping & alignment

# In[30]:


sensors = pd.read_pickle('proj5_sensors.pkl')


# In[31]:


sensors


# In[32]:


freq = f"{params['sensors_periods']}{params['sensors_units']}"


# In[33]:


df_5 = sensors.pivot(columns='device_id', values='value')


# In[34]:


df_5


# In[35]:


new_index = pd.date_range(df_5.index.round(freq).min(), df_5.index.round(freq).max(), freq=freq)
df_5 = df_5.reindex(new_index.union(df_5.index)).interpolate(method='linear')


# In[36]:


df_5


# In[37]:


df_5 = df_5.reindex(new_index)


# In[38]:


df_5


# In[39]:


df_5.dropna(how='any', inplace=True)


# In[40]:


df_5


# In[41]:


df_5.to_pickle('proj5_ex05.pkl')


# In[ ]:




