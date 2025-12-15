import json

data = {'Name': 'Suneel', 'Age': "18"}
with open("data2.json", 'w') as jf:
    json.dump(data, jf)