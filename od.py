import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# This line lets us plot on our ipython notebook
# %matplotlib inline
# Hint: You can import multiple files with a for loop,
#  or building a function, without having to declare them individually
# df_12 = pd.read_csv("./Rn_OD_1-2.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# # print(df_12.head)

# df_01 = pd.read_csv("./Rn_OD_0-1 (1).txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# combined_flow = df_01.join(df_12['flow'], lsuffix='0-1', rsuffix='1-2')
# combined_flow[:5][['flow0-1', 'flow1-2']].transpose().plot(kind='area', stacked=False, legend=True, title='Tower Flows')
# # combined_flow[:10]
# print(combined_flow)

# visualizes the flow within the cell phone towers throughout the 2 different time ranges.

# Creating a new Axes with specified dimensions and a grey background
# plt.xlabel('flow0-1')
# plt.ylabel('flow1-2')
# plt.show()
# print(plt)

'''
An area plot with four different areas:
The average flow values across all towers
The maximum flow values across all towers
The minimum flow values across all towers
The median flow values across all towers

'''
# average of the 4 flow tower values
# df_12 = pd.read_csv("./data/Rn_OD_1-2.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# df_01 = pd.read_csv("./data/Rn_OD_0-1 (1).txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# combined_flow = df_01.join(df_12['flow'], lsuffix='0-1', rsuffix='1-2')
# df_10_11 = pd.read_csv("./data/Rn_OD_10-11.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# df_11_12 = pd.read_csv("./data/Rn_OD_11-12.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# combined_flow2 = combined_flow.join(df_10_11['flow'], lsuffix='1-2', rsuffix='10-11')
# combined_flow3 = combined_flow2.join(df_11_12['flow'], lsuffix='10-11', rsuffix='11-12')
# avg_flow = combined_flow3[:5][['flow0-1', 'flow1-2','flow10-11','flow11-12']].mean()
# avg_flow.transpose().plot(kind='area', stacked=False, legend=True, title='Tower Flows')
# plt.xlabel('flow10-11-avg')
# plt.ylabel('flow11-12-avg')
# plt.show()
# print(plt)

# maximum of the 4 flow values
# df_12 = pd.read_csv("./data/Rn_OD_1-2.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# df_01 = pd.read_csv("./data/Rn_OD_0-1 (1).txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# combined_flow = df_01.join(df_12['flow'], lsuffix='0-1', rsuffix='1-2')
# df_10_11 = pd.read_csv("./data/Rn_OD_10-11.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# df_11_12 = pd.read_csv("./data/Rn_OD_11-12.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# combined_flow2 = combined_flow.join(df_10_11['flow'], lsuffix='1-2', rsuffix='10-11')
# combined_flow3 = combined_flow2.join(df_11_12['flow'], lsuffix='10-11', rsuffix='11-12')
# max_flow = combined_flow3[:5][['flow0-1', 'flow1-2','flow10-11','flow11-12']].max()
# max_flow.transpose().plot(kind='area', stacked=False, legend=True, title='Tower Flows')
# plt.xlabel('flow10-11-max')
# plt.ylabel('flow11-12-max')
# plt.show()
# print(plt)



# minimum of the 4 flow values
# df_12 = pd.read_csv("./data/Rn_OD_1-2.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# df_01 = pd.read_csv("./data/Rn_OD_0-1 (1).txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# combined_flow = df_01.join(df_12['flow'], lsuffix='0-1', rsuffix='1-2')
# df_10_11 = pd.read_csv("./data/Rn_OD_10-11.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# df_11_12 = pd.read_csv("./data/Rn_OD_11-12.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# combined_flow2 = combined_flow.join(df_10_11['flow'], lsuffix='1-2', rsuffix='10-11')
# combined_flow3 = combined_flow2.join(df_11_12['flow'], lsuffix='10-11', rsuffix='11-12')
# min_flow = combined_flow3[:5][['flow0-1', 'flow1-2','flow10-11','flow11-12']].min()
# min_flow.transpose().plot(kind='area', stacked=False, legend=True, title='Tower Flows')
# plt.xlabel('flow10-11-min')
# plt.ylabel('flow11-12-min')
# plt.show()
# print(plt)

# median of the 4 flow values
df_12 = pd.read_csv("./data/Rn_OD_1-2.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
df_01 = pd.read_csv("./data/Rn_OD_0-1 (1).txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
combined_flow = df_01.join(df_12['flow'], lsuffix='0-1', rsuffix='1-2')
df_10_11 = pd.read_csv("./data/Rn_OD_10-11.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
df_11_12 = pd.read_csv("./data/Rn_OD_11-12.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
combined_flow2 = combined_flow.join(df_10_11['flow'], lsuffix='1-2', rsuffix='10-11')
combined_flow3 = combined_flow2.join(df_11_12['flow'], lsuffix='10-11', rsuffix='11-12')
median_flow = combined_flow3[:5][['flow0-1', 'flow1-2','flow10-11','flow11-12']].median()
median_flow.transpose().plot(kind='area', stacked=False, legend=True, title='Tower Flows')
plt.xlabel('flow10-11-median')
plt.ylabel('flow11-12-median')
plt.show()
print(plt)
