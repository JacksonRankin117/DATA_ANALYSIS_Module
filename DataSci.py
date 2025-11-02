import glob
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import cKDTree

# ==========================
# 1. Load Gaia CSV files in chunks
# ==========================
file_list = glob.glob("/Users/jackson.rankin/Desktop/Student/6/CSE310/DATA_ANALYSIS_Module/Gaia_Data/*.csv.gz")
print(f"Found {len(file_list)} CSV files.")

chunksize = 500_000  # Adjust based on RAM
dfs = []

for file in file_list:
    print(f"Processing file: {file}")
    for chunk in pd.read_csv(file, chunksize=chunksize):
        # Drop missing essential columns
        chunk = chunk.dropna(subset=['ra', 'dec', 'parallax', 'phot_g_mean_mag'])
        # Keep only positive parallaxes
        chunk = chunk[chunk['parallax'] > 0]
        dfs.append(chunk)

gaia_df = pd.concat(dfs, ignore_index=True)
print(f"Total stars after cleaning: {len(gaia_df)}")

# ==========================
# 2. Derived quantities
# ==========================
# Distance in parsecs
gaia_df['distance_pc'] = 1000 / gaia_df['parallax']

# Proper motion and tangential velocity
if 'pmra' in gaia_df.columns and 'pmdec' in gaia_df.columns:
    gaia_df['pm_total'] = np.sqrt(gaia_df['pmra']**2 + gaia_df['pmdec']**2)
    gaia_df['v_tan_kms'] = 4.74 * gaia_df['pm_total'] * gaia_df['distance_pc'] / 1000

# Absolute magnitude in G-band
gaia_df['abs_g'] = gaia_df['phot_g_mean_mag'] - 5 * np.log10(gaia_df['distance_pc'] / 10)

# ==========================
# 3. Basic statistics
# ==========================
print("Distance statistics:")
print(gaia_df['distance_pc'].describe())

if 'v_tan_kms' in gaia_df.columns:
    print("Tangential velocity statistics (km/s):")
    print(gaia_df['v_tan_kms'].describe())

print("Absolute G magnitude statistics:")
print(gaia_df['abs_g'].describe())

# ==========================
# 4. Filtering examples
# ==========================
# Nearby stars
nearby_stars = gaia_df[gaia_df['distance_pc'] <= 100]
print(f"Stars within 100 pc: {len(nearby_stars)}")

# Bright stars
bright_stars = gaia_df[gaia_df['phot_g_mean_mag'] < 10]
print(f"Bright stars (G < 10): {len(bright_stars)}")

# High tangential velocity stars (>200 km/s)
if 'v_tan_kms' in gaia_df.columns:
    high_vel_stars = gaia_df[gaia_df['v_tan_kms'] > 200]
    print(f"High tangential velocity stars (>200 km/s): {len(high_vel_stars)}")

# ==========================
# 5. Binning by distance
# ==========================
distance_bins = [0, 50, 100, 200, 500, 1000, 5000, 10000]
gaia_df['dist_bin'] = pd.cut(gaia_df['distance_pc'], bins=distance_bins)

bin_summary = gaia_df.groupby('dist_bin').agg(
    count=('source_id', 'count'),
    mean_abs_g=('abs_g', 'mean'),
    mean_vtan=('v_tan_kms', 'mean')
)
print("Binned distance summary:")
print(bin_summary)

# ==========================
# 6. Sampling for plotting
# ==========================
sample_frac = 1
plot_sample = gaia_df.sample(frac=sample_frac, random_state=42)

plt.figure(dpi=200)
plt.hist2d(gaia_df['ra'], gaia_df['dec'], bins=2000)
plt.xlabel("RA (deg)")
plt.ylabel("Dec (deg)")
plt.title("Sky distribution of Gaia stars")
plt.savefig("Gaia_2D_Hist.png")

plt.figure(dpi=200)
plt.hist(gaia_df['distance_pc'], bins=200)
plt.yscale('log')
plt.xlabel("Distance (pc)")
plt.ylabel("Number of stars")
plt.title("Histogram of Star Distances")
plt.savefig("Gaia_Distance_Hist.png")

if 'v_tan_kms' in gaia_df.columns:
    plt.figure(figsize=(8,6))
    plt.scatter(gaia_df['abs_g'], gaia_df['v_tan_kms'], s=1, alpha=0.3)
    plt.xlabel("Absolute Magnitude")
    plt.ylabel("Tangential Velocity (km/s)")
    plt.title("Absolute Magnitude vs Tangential Velocity")
    plt.savefig("Gaia_Mag_Vel.png")

# ==========================
# 7. Statistical analysis per distance bin
# ==========================
for b in gaia_df['dist_bin'].cat.categories:
    subset = gaia_df[gaia_df['dist_bin'] == b]
    if len(subset) == 0:
        continue
    print(f"Distance bin: {b}")
    print(f"  Count: {len(subset)}")
    print(f"  Mean abs G: {subset['abs_g'].mean():.2f}")
    if 'v_tan_kms' in subset.columns:
        print(f"  Mean v_tan: {subset['v_tan_kms'].mean():.2f}")

# ==========================
# 8. High-velocity star analysis
# ==========================
if 'v_tan_kms' in gaia_df.columns:
    hv_top = gaia_df.nlargest(10, 'v_tan_kms')
    print("Top 10 high tangential velocity stars:")
    print(hv_top[['source_id', 'v_tan_kms', 'distance_pc', 'abs_g']])

# ==========================
# 9. KDTree nearest neighbor search (example clustering)
# ==========================
coords = np.vstack((gaia_df['ra'], gaia_df['dec'])).T
tree = cKDTree(coords)

# Find nearest neighbor distance for first 1000 stars
distances, indices = tree.query(coords[:1000], k=2)
nearest_distances = distances[:,1]  # ignore self-distance (0)
plt.figure(dpi=200)
plt.hist(nearest_distances, bins=50, color='orange')
plt.xlabel("Nearest neighbor angular distance (deg)")
plt.ylabel("Number of stars")
plt.title("Nearest neighbor distance distribution (sample 1000 stars)")
plt.savefig("Gaia_Neighbor_Hist.png")

# ==========================
# 11. Summary plots by distance bin
# ==========================
bin_stats = gaia_df.groupby('dist_bin')['v_tan_kms'].mean()
plt.figure(figsize=(8,6))
bin_stats.plot(kind='bar', color='green')
plt.xlabel("Distance Bin")
plt.ylabel("Mean Tangential Velocity (km/s)")
plt.title("Mean Tangential Velocity per Distance Bin")
plt.savefig("Gaia_Vel_Dist")

# ==========================
# 12. Histogram of absolute magnitudes
# ==========================
plt.figure(figsize=(8,6))
plt.hist(gaia_df['abs_g'], bins=200, color='purple', alpha=0.7)
plt.xlabel("Absolute G Magnitude")
plt.ylabel("Number of stars")
plt.title("Histogram of Absolute Magnitudes")
plt.savefig("Gaia_Mag_Hist.png")

# ==========================
# 13. Scatter plot colored by distance
# ==========================
plt.figure(figsize=(8,6))
plt.scatter(plot_sample['ra'], plot_sample['dec'], s=1, c=plot_sample['distance_pc'], cmap='viridis', alpha=0.5)
plt.colorbar(label='Distance (pc)')
plt.xlabel("RA (deg)")
plt.ylabel("Dec (deg)")
plt.title("Sky distribution colored by distance")
plt.show()
# plt.savefig("Gaia_Dist_Position.png")
