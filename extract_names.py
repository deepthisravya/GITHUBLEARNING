import pandas as pd

# Extract a single column as a DataFrame
firstname_df = pd.read_csv("/Users/deepthisravyasusarla/Desktop/PythonLearning/GitHubLearning/customers-1000.csv", usecols=["First Name"])
lastname_df = pd.read_csv("/Users/deepthisravyasusarla/Desktop/PythonLearning/GitHubLearning/customers-1000.csv", usecols=["Last Name"])

for i in range(len(firstname_df)):
    first = firstname_df.iloc[i, 0]
    last = lastname_df.iloc[i, 0]
    print(f"First name is: {first}, Last Name is: {last}")
    print(f"********************************************")