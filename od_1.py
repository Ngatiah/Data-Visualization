import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

'''
 An area plot based on the values of 5 towers with flow values that are closer to the average trend.

'''

# df_12 = pd.read_csv("./Rn_OD_1-2.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# df_01 = pd.read_csv("./Rn_OD_0-1 (1).txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# combined_flow = df_01.join(df_12['flow'], lsuffix='0-1', rsuffix='1-2')
# df_10_11 = pd.read_csv("./Rn_OD_10-11.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# df_11_12 = pd.read_csv("./Rn_OD_11-12.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# df_12_13 = pd.read_csv("./Rn_OD_12-13.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
# combined_flow2 = combined_flow.join(df_10_11['flow'], lsuffix='1-2', rsuffix='10-11')
# combined_flow3 = combined_flow2.join(df_11_12['flow'], lsuffix='10-11', rsuffix='11-12')
# combined_flow4 = combined_flow3.join(df_12_13['flow'], lsuffix='11-12', rsuffix='12-13')
# print(combined_flow4.columns)
# listf = ['flow0-1', 'flow1-2','flow10-11','flow11-12','flow'] 
# avg_flow = combined_flow4[:5][listf].mean()
# combined_flow4['distance_to_avg'] = combined_flow4[listf].sub(avg_flow).abs().sum(axis=1)
# # Step 5: Select 5 towers closest to average
# closest_to_avg = combined_flow4.nsmallest(5, 'distance_to_avg')[listf]
# # Step 6: Plot
# closest_to_avg.transpose().plot(kind='area', stacked=False, legend=True, title='5 Towers Closest to Average Flow')
# plt.xlabel('Time Range')
# plt.ylabel('Flow')
# plt.show()

'''
An area plot based on the outlier values. 
You will plot 3 towers with flow values that are closer to the minimum trend, 
and towers with flow values that are closer to the maximum trend.
'''
df_12 = pd.read_csv("./data/Rn_OD_1-2.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
df_01 = pd.read_csv("./data/Rn_OD_0-1 (1).txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
combined_flow = df_01.join(df_12['flow'], lsuffix='0-1', rsuffix='1-2')
df_10_11 = pd.read_csv("./data/Rn_OD_10-11.txt", header=None, names=['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow'])
combined_flow2 = combined_flow.join(df_10_11['flow'], lsuffix='1-2', rsuffix='10-11')
print(combined_flow2.columns)
listf = ['flow0-1', 'flow1-2','flow'] 
max_flow = combined_flow2[:5][listf].max()
# min_flow = combined_flow2[:5][listf].min()
combined_flow2['distance_to_avg'] = combined_flow2[listf].sub(max_flow).abs().sum(axis=1)
# combined_flow2['distance_to_avg'] = combined_flow2[listf].sub(min_flow).abs().sum(axis=1)
# Step 5: Select 3 towers closest to minimum and maximum
closest_to_avg = combined_flow2.nsmallest(3, 'distance_to_avg')[listf]
# Step 6: Plot
# closest_to_avg.transpose().plot(kind='area', stacked=False, legend=True, title='3 Towers Closest to Minimum Flow Trend')
closest_to_avg.transpose().plot(kind='area', stacked=False, legend=True, title='3 Towers Closest to Maximum Flow Trend')
plt.xlabel('Time Range')
plt.ylabel('Minimum Trend Flow')
plt.show()