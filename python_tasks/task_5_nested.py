# Task: Deep Dictionary Navigation
# Instructions: Extract 'year'. If any key is missing, return "Unknown".

def get_vehicle_year(data):
    if 'specs' in data.keys():
        if 'model_info' in data['specs'].keys():
            if 'year' in data['specs']['model_info'].keys():
                return data['specs']['model_info']['year']
    return "Unknown"

# Test Case
vehicle = {'specs': {'model_info': {'year': 2024}}}
# Expected: 2024
print(get_vehicle_year(vehicle))