import numpy as np
import pandas as pd


def stats_generate(columns):
    features = {
        "lights_on" : np.random.choice([0, 1], p=[0.3, 0.7]),
        "road_surface" : np.random.choice(['asphalt', 'concrete', 'gravel', 'dirt', 'ice']),
        "priority" : np.random.choice([0, 1, 2, 3], p=[0.3, 0.4, 0.2, 0.1]),
        "x" : np.random.uniform(0, 100),
        "y" : np.random.uniform(0, 100),
        "speed" : np.random.uniform(0,50),
        "direction" : np.random.uniform(0, 2*np.pi)
    }

    series = pd.Series(features)

    if columns == 7:
        return series
    elif columns < 7:
        return series.iloc[:columns]
    else:
        more_columns = columns - 7
        more_features = {f"features_{i}" : np.random.uniform(-20,20) for i in range(more_columns)}
        return pd.concat([series, pd.Series(more_features)])

print(stats_generate(10))

def collision_function(obj1, obj2):
    if "y" in obj1 and "y" in obj2:
        distance = np.hypot(obj1['x'] - obj2['x'], obj1['y'] - obj2['y'])
    else:
        distance = np.abs(obj1["x"] - obj2["x"])

    moving_towards = True
    if "direction" in obj1 and "direction" in obj2:
        angle_diff = abs(obj1['direction'] - obj2['direction'])
        angle_diff = min(angle_diff, 2*np.pi - angle_diff)
        moving_towards = angle_diff < (np.pi/3)

    road_risk = {
        'asphalt': 0.3,
        'concrete': 0.4,
        'gravel': 0.7,
        'dirt': 0.8,
        'ice': 1.0
    }
    road_surface = obj1.get('road_surface')
    road_risk_factor = road_risk.get(road_surface, 0.5)  
    bad_road = road_risk_factor > 0.6

    if "speed" in obj1 and "speed" in obj2:
        total_speed = obj1['speed'] + obj2['speed']
        collision_threshold = 1.5 + 0.05 * total_speed
        close_enough = distance < collision_threshold
    else:
        total_speed = 0
        collision_threshold = 10.0
        close_enough = distance < collision_threshold

    both_high_priority = (obj1.get('priority', 0) >= 2 and obj2.get('priority', 0) >= 2)

    no_lights = (obj1.get('lights_on', 0) == 0 and obj2.get('lights_on', 0) == 0)

    collision = 0
    risk = 0
    if close_enough and moving_towards:
        risk = 0.5
        
    if both_high_priority:
        risk += 0.3
    
    if no_lights:
        risk += 0.2
    
    if bad_road:
        risk += 0.2
    
    if total_speed > 15:
        risk += 0.2

    if risk >= 0.4:
        collision = 1

    elif (obj1.get('priority', 0) == 3 or obj2.get('priority', 0) == 3) and distance < 2.0:
        collision = 1

    return collision


class GeneratorDataFrame:

    def __init__(self, columns, string):
        self.columns = columns
        self.string = string

    def generator(self):
        data = []  
        
        for i in range(self.string):
            obj1 = stats_generate(self.columns)
            obj2 = stats_generate(self.columns)
            obj2["road_surface"] = obj1["road_surface"]
            target = collision_function(obj1, obj2)
            
            row = {
                **{f'obj1_{k}': v for k, v in obj1.items()},
                **{f'obj2_{k}': v for k, v in obj2.items()},
                'collision': target
            }
            
            data.append(row)  
        return pd.DataFrame(data)
