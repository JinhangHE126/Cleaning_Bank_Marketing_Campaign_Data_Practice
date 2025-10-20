import pandas as pd

import numpy as np

# import pandas as pd

# import numpy as np

df = pd.read_csv("bank_marketing.csv")
print(f"the features of this file is : {df.columns}")


# client.csv clean

# job:     Change "." to "_"
df["job"] = df["job"].str.replace(".", "_", regex=False)

# education: 	Change "." to "_" and "unknown" to np.NaN
"""
str.replace: used for string to string replacement
.replace: used for value to value replacement
"""
tem = np.nan
df["education"] = df["education"].str.replace(".", "_", regex=False)
df["education"] = df["education"].replace("unknown", tem)

# credit_default		Convert to boolean data type:    1 if "yes", otherwise 0
df["credit_default"] = df["credit_default"].apply(lambda x: 1 if x == "yes" else 0)
# df['credit_default'] = df['credit_default'].map({'yes' : 1, 'no': 0 , 'unknown' : 0})

# mortgage		Convert to boolean data type:    1 if "yes", otherwise 0
df["mortgage"] = df["mortgage"].apply(lambda x: 1 if x == "yes" else 0)


# ----------------------------
# campaign.csv cleaning
df["previous_outcome"] = df["previous_outcome"].apply(
    lambda x: 1 if x == "success" else 0
)

df["campaign_outcome"] = df["campaign_outcome"].apply(lambda x: 1 if x == "yes" else 0)


df["year"] = 2022


"""
Create from a combination of day, month, and a newly created year column 
(which should have a value of 2022);
Format = "YYYY-MM-DD"
"""

# print(df['month'])
df["month_tem"] = df["month"]
df["month"] = pd.to_datetime(df["month"], format="%b").dt.month
# print(df['month_num'])
# print(f'the features of this file is : {df.columns}')

df["last_contact_date"] = pd.to_datetime(df[["year", "month", "day"]])


df["last_contact_date"] = df["last_contact_date"].dt.strftime("%Y-%m-%d")
# print(df['last_contact_date'])


#  economics.csv


# Split the dataset into three goal files

# CLIENT DATAFRAME
client = df[
    ["client_id", "age", "job", "marital", "education", "credit_default", "mortgage"]
].copy()

# CAMPAIGN DATAFRAME
campaign = df[
    [
        "client_id",
        "number_contacts",
        "contact_duration",
        "previous_campaign_contacts",
        "previous_outcome",
        "campaign_outcome",
        "last_contact_date",
    ]
].copy()

# ECONOMICS DATAFRAME
economics = df[["client_id", "cons_price_idx", "euribor_three_months"]].copy()


"""
ensure the types of each feature of each three splitted data subset 
are the same with the initial data types
"""

# convert the datatype
client = client.astype(
    {
        "client_id": "int64",
        "age": "int64",
        "job": "string",
        "marital": "string",
        "education": "string",
        "credit_default": "bool",
        "mortgage": "bool",
    }
)

campaign = campaign.astype(
    {
        "client_id": "int64",
        "number_contacts": "int64",
        "contact_duration": "int64",
        "previous_campaign_contacts": "int64",
        "previous_outcome": "bool",
        "campaign_outcome": "bool",
        "last_contact_date": "string",
    }
)

economics = economics.astype(
    {
        "client_id": "int64",
        "cons_price_idx": "float64",
        "euribor_three_months": "float64",
    }
)

"""
Split the datafile
"""
client.to_csv("client.csv", index=False)
campaign.to_csv("campaign.csv", index=False)
economics.to_csv("economics.csv", index=False)

print(" Files saved successfully:")
print(" - client.csv")
print(" - campaign.csv")
print(" - economics.csv")
