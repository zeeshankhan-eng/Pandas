import pandas as pd

data = {'Name': ['Zeeshan', 'Burhan', 'Sami'], 
        'Age': [25, 30, 35],
        'City': ['New York', 'Los Angeles', 'Chicago'],
        'Salary': [50000, 60000, 70000]

        }

df = pd.DataFrame(data)

print(df)