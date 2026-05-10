#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import geopandas as gpd
import json
import contextily as cx
import osmnx as ox
import matplotlib.pyplot as plt


# In[2]:


params = json.load(open('proj4_params.json'))


# In[3]:


params


# # Exercise 1: Loading data and basic operations

# In[4]:


gdf_1 = gpd.GeoDataFrame.from_file('proj4_points.geojson')


# In[5]:


gdf_1


# In[6]:


gdf_1.crs


# In[7]:


gdf_1.to_crs('epsg:2180', inplace=True)


# In[8]:


gdf_1.plot()


# In[9]:


gdf_1['buffer_geom'] = gdf_1.geometry.buffer(100)


# In[10]:


joined = gpd.sjoin(gdf_1, gdf_1.set_geometry('buffer_geom'), predicate='intersects')   


# In[11]:


joined


# In[12]:


counts = joined.groupby(f"{params['id_column']}_left").size().reset_index(name='count')


# In[13]:


joined.columns


# In[14]:


counts


# In[15]:


counts = counts.rename(columns={f"{params['id_column']}_left" : params['id_column']})


# In[16]:


counts


# In[17]:


counts.to_csv('proj4_ex01_counts.csv', index=False)


# In[18]:


gdf_1.to_crs('epsg:4326', inplace=True)


# In[19]:


gdf_1


# In[20]:


df_coords = gpd.GeoDataFrame()


# In[21]:


df_coords[params['id_column']] = gdf_1[params['id_column']]


# In[22]:


df_coords


# In[23]:


df_coords['lat'] = gdf_1.geometry.y.apply(lambda y: round(y, 7))
df_coords['lon'] = gdf_1.geometry.x.apply(lambda x: round(x, 7))


# In[24]:


df_coords


# In[25]:


df_coords.to_csv('proj4_ex01_coords.csv', index=False)


# # Exercise 2: Loading data from OpenStreetMap

# In[26]:


gdf_osm = ox.features_from_place(params['city'], tags={'highway': ['tertiary', 'motorway']})


# In[27]:


gdf_osm.plot()


# In[28]:


gdf_osm.crs


# In[29]:


gdf_osm


# In[30]:


from shapely.ops import linemerge

gdf_osm['geometry'] = gdf_osm['geometry'].apply(lambda x: linemerge(x) if x.geom_type == 'MultiLineString' else x)


# In[31]:


gdf_osm = gdf_osm.reset_index()[['id', 'name', 'geometry']]


# In[32]:


gdf_osm.rename(columns={'id' : 'osm_id'}, inplace=True)


# In[33]:


gdf_osm


# In[34]:


gdf_osm.to_file('proj4_ex02_roads.geojson', driver='GeoJSON')


# # Exercise 3: Spatial joins

# In[35]:


gdf_osm.to_crs('epsg:2180', inplace=True)


# In[36]:


gdf_osm['buffer_geom'] = gdf_osm.buffer(50, cap_style=2)


# In[37]:


joined = gpd.sjoin(gdf_1.to_crs('epsg:2180'), gdf_osm.set_geometry('buffer_geom'), predicate='within')


# In[38]:


joined


# In[39]:


result = joined.groupby('name').size().reset_index(name='point_count')


# In[40]:


result


# In[41]:


result.to_csv('proj4_ex03_streets_points.csv', index=False)


# # Exercise 4: Drawing maps

# In[42]:


gdf_4 = gpd.read_file('proj4_countries.geojson')


# In[43]:


gdf_4.plot()


# In[44]:


gdf_4.to_crs('epsg:3857', inplace=True)


# In[45]:


gdf_4.crs


# In[46]:


gdf_4.plot()


# In[47]:


gdf_4['geometry'] = gdf_4['geometry'].boundary


# In[48]:


gdf_4.plot()


# In[49]:


gdf_4.to_pickle('proj4_ex04_gdf.pkl')


# In[ ]:


for _, row in gdf_4.iterrows():
    row = gpd.GeoDataFrame([row], crs=gdf_4.crs)
    ax = row.plot()
    cx.add_basemap(ax, crs=gdf_4.crs.to_string())
    plt.savefig(f"proj4_ex04_{row['name'].iloc[0].lower()}.png")


# In[ ]:




