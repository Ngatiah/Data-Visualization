import pandas as pd
'''
A function that merges the 24 hour ranges into a single DataFrame. 
The function must have the following inputs/outputs:
Inputs: 1. A file path to extract the different files from * A column name to merge into a single DataFrame 
* A list of column names for the DataFrame
Outputs: 1. A DataFrame with the merged columns

'''
colNameList = []
def mergerFrame(path,colName):
    colNameList.extend(colName)
    df = pd.read_csv(path,header=None, names=colNameList)
    return df

print(mergerFrame('./data/Rn_OD_1-2.txt',['oid', 'did', 'close_rid_origin', 'close_rid_dest', 'flow']))
