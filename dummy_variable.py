import pandas as pd

data = {
    'City': ['Delhi', 'Mumbai', 'Chennai', 'Delhi']
}

df = pd.DataFrame(data)

# creating dummy variables
dummy = pd.get_dummies(df['City'])

print(dummy)