from pybaseball import playerid_lookup
from pybaseball import statcast_pitcher
import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.patches as mpatches

# unique_pitches = df['pitch_name'].unique()
#         legend_handles = [
#             mpatches.Patch(color=colors[pitch], label=pitch)
#             for pitch in unique_pitches if pitch in colors
#         ]
# pd.set_option('display.max_columns', None)

df1 = statcast_pitcher('2025-01-01', '2025-12-31', 477132)
print(df1['pitch_name'].unique())

class EmptyDataFrameException(Exception):
    """Custom exception for an empty DataFrame."""
    pass
class NoPitchClassifiedException(Exception):
    '''Custom exception for non classified pitch'''
    pass
class NoPitchRecordException(Exception):
    '''Custom exception for if pitcher didn't pitch in this period'''
    pass

while True:
    try:
        last_name = input('last name : ')
        first_name = input('first name : ')
        player_info_df = playerid_lookup(last_name, first_name)

        if player_info_df.empty:
            raise EmptyDataFrameException(f'There is no player name {last_name}, {first_name}'
                                          )
        print(player_info_df)
        
        player_num = int(input('player number : '))
        start_date = str(input('start_date(yyyy-mm-dd) : '))
        end_date = str(input('end date(yyyy-mm-dd) : '))

        stats = statcast_pitcher(start_date, end_date, player_num)
        
        if stats.empty:
            raise NoPitchRecordException(f'This player did not pitch in this period')
        
        pitches = stats[['pitch_name', 'pfx_x', 'pfx_z', 'release_speed']]
        pitch_count = len(pitches)
        df = pitches.dropna()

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
        
        df['Color'] = df['pitch_name'].map(colors)
        
        if df['Color'].isna().any():
            raise NoPitchClassifiedException('No pitch classified')

        fig = plt.figure()
        ax = fig.add_subplot(111, projection='3d')

        x = df['pfx_x']
        y = df['release_speed']
        z = df['pfx_z']

        ax.scatter(x,y,z,c = df['Color'], alpha = 0.7)
        ax.set_title(f'{first_name} {last_name} pitch scatter plot, {pitch_count} pithches')
        ax.set_xlabel('LHB <-- horizontal movement --> RHB')
        ax.set_ylabel('release speed')
        ax.set_zlabel('vertical movement')

        unique_pitches = df['pitch_name'].unique()
        pitch_color = [
            mpatches.Patch(color = colors[pitch], label = pitch)
            for pitch in unique_pitches
            ]

        plt.legend(handles = pitch_color, loc = 'best')
        plt.show()
        break

    except EmptyDataFrameException as e:
        print(f"Error: {e}")
    
    except NoPitchClassifiedException as e:
        print(f'Error: {e}')
    
    except NoPitchRecordException as e:
        print(f'Error : {e}')