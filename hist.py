
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import pandas as pd
import glob

files = glob.glob("/Users/jackson.rankin/Desktop/Student/6/CSE310/DATA_ANALYSIS_Module/Gaia_Data/*.csv.gz")

dfs = [pd.read_csv(f) for f in files]

df = pd.concat(dfs, ignore_index=True)

plt.hist2d(df['ra'], df['dec'], bins=2000, cmap='gnuplot2')

plt.title("Gaia GDR1 Star Positions")
plt.xlabel("Right Ascension (degrees)")
plt.ylabel("Declination (degrees)")

plt.colorbar(label="Stars/Bin")
plt.show()