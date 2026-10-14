from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

pd.set_option('display.max_columns', None)
ROOT = Path(__file__).resolve().parents[1]
pep = pd.read_csv(ROOT / 'data' / 'raw' / 'pep.csv')
uce = pd.read_csv(ROOT / 'data' / 'raw' / 'uce.csv')

pep_loc = pep[['plate_x', 'plate_z', 'pitch_name', 'arm_angle']]
uce_loc = uce[['plate_x', 'plate_z', 'pitch_name', 'arm_angle']]

pep_loc = pep_loc[pep_loc['pitch_name'] == '4-Seam Fastball']
uce_loc = uce_loc[uce_loc['pitch_name'] == '4-Seam Fastball']

pep_angle = pep_loc['arm_angle'].mean()
uce_angle = uce_loc['arm_angle'].mean()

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

pep_loc['colors'] = pep_loc['pitch_name'].map(colors)
uce_loc['colors'] = uce_loc['pitch_name'].map(colors)

pep_fit_line = np.polyfit(pep_loc['plate_x'], pep_loc['plate_z'], 1)
uce_fit_line = np.polyfit(uce_loc['plate_x'], uce_loc['plate_z'], 1)

fig, axes = plt.subplots(1,2, figsize = (8,6))

axes[0].scatter(pep_loc['plate_x'], pep_loc['plate_z'], c = pep_loc['colors'])
axes[1].scatter(uce_loc['plate_x'], uce_loc['plate_z'], c = uce_loc['colors'])

axes[0].set_title(f'Pepiot, arm angle = {pep_angle}, \n r^2 = {pep_fit_line[0]}')
axes[1].set_title(f'Uceta, arm angle = {uce_angle}, \n r^2 = {uce_fit_line[0]}')
plt.tight_layout()
plt.savefig(ROOT / 'outputs' / 'figures' / 'pepiot_uceta_location.png', dpi=150, bbox_inches='tight')
plt.close()
