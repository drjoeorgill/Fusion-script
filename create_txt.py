import pandas as pd


df = pd.read_hdf('625_5.hdf5')

coordinates = df.loc[0,['x','y']]

#write df as a txt file with 2 columns (x,y) separated by a comma, accessable in circles_from_df.py

with open('output.txt', 'w') as f:
    for i in range(len(coordinates)):
        x_coord = coordinates['x'].iloc[i]
        y_coord = coordinates['y'].iloc[i]
        f.write(f"{x_coord}, {y_coord}\n")
    