import pandas as pd

def load_data(path):
    return pd.read_csv("data\\amazon.csv")

def preprocess(df):
    df=df[["discounted_price","actual_price","rating"]].copy()
    df["discounted_price"]=df["discounted_price"].str.replace("₹","").str.replace(",","").astype(float)
    df["actual_price"]=df["actual_price"].str.replace("₹","").str.replace(",","").astype(float)
    df["rating"]=pd.to_numeric(df["rating"],errors='coerce')


    df=df.dropna()
    X=df[["discounted_price","actual_price"]]
    y=df["rating"]

    return X,y
