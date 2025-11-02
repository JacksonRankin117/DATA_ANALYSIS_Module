import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import glob

# Parameters
data_path = "/Users/jackson.rankin/Desktop/Student/6/CSE310/DATA_ANALYSIS_Module/Gaia_Data/*.csv.gz"
sample_per_file = 1000  # Number of stars to sample from each file
max_total_points = 10000  # Maximum total points to plot

# Load files
files = glob.glob(data_path)
dfs = []

for f in files:
    try:
        df_file = pd.read_csv(f)
        # Keep only stars with valid parallax
        df_file = df_file[df_file['parallax'] > 0]
        # Sample stars from this file
        n_sample = min(sample_per_file, len(df_file))
        dfs.append(df_file.sample(n=n_sample, random_state=42))
    except Exception as e:
        print(f"Error reading {f}: {e}")

# Concatenate all sampled stars
df = pd.concat(dfs, ignore_index=True)

# Limit total points to max_total_points
if len(df) > max_total_points:
    df = df.sample(n=max_total_points, random_state=42)

# RA, Dec in degrees; parallax in milliarcseconds
ra = np.deg2rad(df['ra'])
dec = np.deg2rad(df['dec'])
distance = 1 # 1000 / df['parallax']  # distance in parsecs

# Spherical to Cartesian
x = distance * np.cos(dec) * np.cos(ra)
y = distance * np.cos(dec) * np.sin(ra)
z = distance * np.sin(dec)

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(x, y, z, s=1, color='deepskyblue', alpha=0.7)

ax.set_xlabel('X [pc]')
ax.set_ylabel('Y [pc]')
ax.set_zlabel('Z [pc]')
ax.set_title(f'3D Star Positions (Sample of {len(df)} stars)')

plt.show()
