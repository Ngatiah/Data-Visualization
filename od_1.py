import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

'''
An area plot with four different areas:
The average flow values across all towers
The maximum flow values across all towers
The minimum flow values across all towers
The median flow values across all towers

'''
# An area plot based on the values of 5 towers with flow values that are closer to the average trend.
df_12 = pd.read_csv("./Rn_OD_1-2.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
df_01 = pd.read_csv("./Rn_OD_0-1 (1).txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
combined_flow = df_01.join(df_12['flow'], lsuffix='0-1', rsuffix='1-2')
df_10_11 = pd.read_csv("./Rn_OD_10-11.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
df_11_12 = pd.read_csv("./Rn_OD_11-12.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
df_12_13 = pd.read_csv("./Rn_OD_12-13.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
combined_flow2 = combined_flow.join(df_10_11['flow'], lsuffix='1-2', rsuffix='10-11')
combined_flow3 = combined_flow2.join(df_11_12['flow'], lsuffix='10-11', rsuffix='11-12')
combined_flow4 = combined_flow3.join(df_12_13['flow'], lsuffix='11-12', rsuffix='12-13')
print(combined_flow4.columns)
listf = ['flow0-1', 'flow1-2','flow10-11','flow11-12','flow'] 
avg_flow = combined_flow4[:5][listf].mean()
combined_flow4['distance_to_avg'] = combined_flow4[listf].sub(avg_flow).abs().sum(axis=1)
# Step 5: Select 5 towers closest to average
closest_to_avg = combined_flow4.nsmallest(5, 'distance_to_avg')[listf]
# Step 6: Plot
closest_to_avg.transpose().plot(kind='area', stacked=False, legend=True, title='5 Towers Closest to Average Flow')
plt.xlabel('Time Range')
plt.ylabel('Flow')
plt.show()

# maximum of the 4 flow values
# combined_flow = df_01.join(df_12['flow'], lsuffix='0-1', rsuffix='1-2')
# max_flow = combined_flow3[:5][['flow0-1', 'flow1-2','flow10-11','flow11-12']].max()
# max_flow.transpose().plot(kind='area', stacked=False, legend=True, title='Tower Flows')
# plt.xlabel('flow10-11-max')
# plt.ylabel('flow11-12-max')
# plt.show()
# # print(plt)



# # minimum of the 4 flow values
# combined_flow = df_01.join(df_12['flow'], lsuffix='0-1', rsuffix='1-2')
# min_flow = combined_flow3[:5][['flow0-1', 'flow1-2','flow10-11','flow11-12']].min()
# min_flow.transpose().plot(kind='area', stacked=False, legend=True, title='Tower Flows')
# plt.xlabel('flow10-11-min')
# plt.ylabel('flow11-12-min')
# plt.show()
# print(plt)

