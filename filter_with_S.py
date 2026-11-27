import pandas as pd
#read the entire csv file onces
df = pd.read_csv("/Users/deepthisravyasusarla/Desktop/PythonLearning/GitHubLearning/customers-1000.csv")

for i in range(len(df)):
    first = str(df.loc[i,  "First Name"])
    last =  str(df.loc[i,  "Last Name"])
    country = str(df.loc[i, "Country"])
    #check if the first name starts with 'S' or 's'
    if first.lower().startswith("s"):
        print(f"First name is: {first}, Last Name is: {last}, country is : {country}")
        print("****************************")