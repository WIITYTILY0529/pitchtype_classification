import pybaseball
from pybaseball import playerid_lookup
from sklearn.neighbors import NearestNeighbors
from pybaseball import statcast_pitcher
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from sklearn.metrics import silhouette_score
import math
import numpy as np
import hdbscan
from sklearn.metrics.pairwise import cosine_distances
from scipy.spatial.distance import cdist


#pd.set_option('display.max_columns', None)
#pitch_name, pfx_x, pfx_z
#print(stats)
#'Sinker' 'Slider' 'Split-Finger' '4-Seam Fastball' 'Slurve' 'Sweeper'

# last_name = input('last name : ')
# first_name = input('first name : ')

# player_info_df = playerid_lookup(last_name, first_name)
# print(player_info_df)

# player_num = int(input('player number : '))
# start_date = str(input('start_date(yyyy-mm-dd) : '))
# end_date = str(input('end date(yyyy-mm-dd) : '))

# stats = statcast_pitcher(start_date, end_date, player_num)
stats = statcast_pitcher('2025-01-01', '2025-12-31', 663554)
pitch = stats[['pitch_name', 'pfx_x', 'pfx_z', 'release_speed']]
pitches = pitch.dropna()

pitch_count = len(pitches)
minimum1 = int(math.log(pitch_count))
minimum2 = 6

df = stats[['pfx_x', 'pfx_z','release_speed']]
raw_data = df.dropna()

# neighbors = NearestNeighbors(n_neighbors=minimum1)
# neighbors_fit = neighbors.fit(data)
# distance, indices = neighbors_fit.kneighbors(data)

# distances = np.sort(distance[:, minimum1-1])
# first_diff = np.diff(distances)
# plt.plot(first_diff)
# plt.title("First Difference of k-distance")
# plt.show()

scaler = StandardScaler()
data = pd.DataFrame(scaler.fit_transform(raw_data), columns=raw_data.columns)

cluster_num = len(pitches['pitch_name'].unique())

norms = np.linalg.norm(data, axis=1, keepdims=True)
data_norm = data / (norms + 1e-10)    

D_euc = cdist(data, data, metric='euclidean')
D_cos = cdist(data_norm, data_norm, metric='cosine')

alpha = 0.03
D_hybrid = alpha * D_euc + (1 - alpha) * D_cos

kmeans = KMeans(n_clusters=cluster_num, random_state=21)
kmeans.fit(data)
labels = kmeans.labels_
pitches['cluster1'] = labels

model1 = DBSCAN(eps=0.13, min_samples=minimum1)
model1.fit(data)
pitches['cluster2'] = model1.fit_predict(data)

# cosine_dist_matrix = cosine_distances(data)

model2 = hdbscan.HDBSCAN(min_cluster_size= minimum1, algorithm='best' ,cluster_selection_method= 'eom', metric= 'precomputed')
model2.fit(D_hybrid)
pitches['cluster3'] = model2.labels_

colors = {'Sinker': 'orange', 
        'Slider': 'yellow', 
        'Split-Finger': 'turquoise', 
        '4-Seam Fastball': 'indianred', 
        'Slurve': 'lightsteelblue', 
        'Sweeper' : 'green',
        'Curveball' : 'deepskyblue',
        'Cutter' : 'darkgoldenrod',
        'Changeup' : 'forestgreen',
        'Pitch Out' : 'black',
        'Knuckle Curve' : 'blueviolet',
        'Eephus' : 'darkgrey',
        'Other' : 'pink',
        'Slow Curve' : 'dodgerblue'}

pitches['Color'] = pitches['pitch_name'].map(colors)

#print(stats['clusters'].unique())

df1 = pitches[pitches['cluster1'] != -1]
df2 = pitches[pitches['cluster2'] != -1]
df3 = pitches[pitches['cluster3'] != -1]

fig, axes = plt.subplots(1,4, figsize=(20,6), subplot_kw={'projection': '3d'})

ax1 = axes[0]
ax2 = axes[1]
ax3 = axes[2]
ax4 = axes[3]

# ax1 = fig.add_subplot(111, projection='3d')
# ax2 = fig.add_subplot(222, projection='3d')
# ax3 = fig.add_subplot(333, projection='3d')

num1 = len(pitches['pitch_name'].unique())
num2 = len(pitches['cluster1'].unique())
num3 = len(pitches['cluster2'].unique())
num4 = len(pitches['cluster3'].unique())

ax1.scatter(-1 * pitches['pfx_x'], pitches['release_speed'], pitches['pfx_z'], c = pitches['Color'], alpha=0.7)
ax2.scatter(-1 * df1['pfx_x'], df1['release_speed'], df1['pfx_z'], c = df1['cluster1'], alpha = 0.7)
ax3.scatter(-1 * df2['pfx_x'], df2['release_speed'], df2['pfx_z'], c = df2['cluster2'], alpha = 0.7)
ax4.scatter(-1 * df3['pfx_x'], df3['release_speed'], df3['pfx_z'], c = df3['cluster3'], alpha = 0.7)

ax1.set_title(f'savant data, {num1} cluster ')
ax2.set_title(f'kmeans clustering, {num2} cluster')
ax3.set_title(f'dbscan clustering, {num3} cluster')
ax4.set_title(f'hdbscan clustering, {num4} cluster')

# plt.savefig('<BASEBALL_ROOT>/01_Research/05_Pitchtype_Classification/outputs/figures/fig.png')
plt.show()

