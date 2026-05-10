#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import sqlite3


# In[2]:


con = sqlite3.connect("proj6_readings.sqlite")
cur = con.cursor()
result = cur.execute("SELECT count(*) from readings;").fetchall()
df = pd.DataFrame(result)
df


# In[3]:


# cur.execute("""CREATE INDEX detector_id ON readings (detector_id);""").fetchall()
# cur.execute("""CREATE INDEX starttime ON readings (starttime);""").fetchall()


# # Exercise 1: Basic counting

# In[4]:


result = cur.execute("SELECT COUNT(DISTINCT detector_id) AS distinct_detectors FROM readings;").fetchall()


# In[5]:


df_1 = pd.DataFrame(result)


# In[6]:


df_1


# In[7]:


df_1.to_pickle('proj6_ex01_detector_no.pkl')


# # Exercise 2: Some stats for the detectors

# In[8]:


query_ex2 = """
SELECT
    detector_id,
    COUNT(count) AS measurement_count,
    MIN(starttime) AS min_starttime,
    MAX(starttime) AS max_starttime
FROM
    readings
GROUP BY
    detector_id
ORDER BY
    detector_id;
"""


# In[9]:


result = cur.execute(query_ex2).fetchall()


# In[10]:


df_2 = pd.DataFrame(result)


# In[11]:


df_2


# In[12]:


df_2.to_pickle('proj6_ex02_detector_stat.pkl')


# # Exercise 3: Moving Window

# In[13]:


query_ex3 = """
SELECT
    detector_id,
    count,
    LAG(count, 1) OVER (
        PARTITION BY detector_id
        ORDER BY starttime
    ) AS prev_count
FROM
    readings
WHERE
    detector_id = 146
ORDER BY
    starttime
LIMIT 500;
"""


# In[14]:


result = cur.execute(query_ex3).fetchall()


# In[15]:


df_3 = pd.DataFrame(result)


# In[16]:


df_3


# In[17]:


df_3.to_pickle('proj6_ex03_detector_146_lag.pkl')


# # Exercise 4: Window

# In[18]:


query_ex4 = """
SELECT
    detector_id,
    count,
    SUM(count) OVER (
        PARTITION BY detector_id
        ORDER BY starttime
        ROWS BETWEEN CURRENT ROW AND 10 FOLLOWING
    ) AS window_sum
FROM
    readings
WHERE
    detector_id = 146
ORDER BY
    starttime
LIMIT 500;
"""


# In[19]:


result = cur.execute(query_ex4).fetchall()


# In[20]:


df_4 = pd.DataFrame(result)


# In[21]:


df_4


# In[22]:


df_4.to_pickle('proj6_ex04_detector_146_sum.pkl')


# In[23]:


con.close()


# In[ ]:




