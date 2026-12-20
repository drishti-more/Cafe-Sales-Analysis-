import pandas as pd
import numpy as np
path=r"C:/Users/DRISHTI/Downloads/cleaned_dirty_cafe_sales.csv"
df=pd.read_csv(path,encoding="latin1")
print(df.shape)
print(df.head())
print(df.info())

print(df.isnull().sum())

df["Transaction Date"]=pd.to_datetime(df["Transaction Date"],errors="coerce")
print(df["Transaction Date"].dtype)
print(df["Transaction Date"].isnull().sum())
df_date=df.dropna(subset=["Transaction Date"])
print("date after droping",df_date)
print(df_date.isnull().sum())

numbers=["Quantity","Price Per Unit","Total Spent"]
for num in numbers:
    df[num]=pd.to_numeric(df[num],errors="coerce")

price_map=df[df["Item"]!="Unknown"].groupby("Item")["Price Per Unit"].median()
mask=df["Price Per Unit"].isna()& (df["Item"]!="Unknown")
if mask.any():
    df.loc[mask,"Price Per Unit"] = df.loc[mask,"Item"].map(price_map)
    
df["Total Spent"]=df["Total Spent"].fillna(df["Quantity"]*df["Price Per Unit"])
df["Price Per Unit"]=df["Price Per Unit"].fillna(df["Total Spent"]/df["Quantity"])
df["Quantity"]=df["Quantity"].fillna(df["Total Spent"]/df["Price Per Unit"])
    

df=df.dropna(subset=["Quantity","Price Per Unit","Total Spent"])
print("after droping",df) 

bad=df["Quantity"]%1!=0
fixed =df["Total Spent"] / df["Price Per Unit"]
ok=bad & (fixed% 1==0) & fixed.between(1,5)
df.loc[ok,"Quantity"]=fixed[ok]
still_bad=df["Quantity"]%1!=0
print("fractinal quantities fixed:",ok.sum(),"| removed:",still_bad.sum())
df=df[~still_bad]

df["Quantity"]=df["Quantity"].round().astype(int)
df["Price Per Unit"]=df["Price Per Unit"].round(2)
df["Total Spent"]=df["Total Spent"].round(2)
print("duplicated values",df.duplicated().sum())
print("duplicated Transaction date",df["Transaction Date"].duplicated().sum())
df_drop=df.dropna(subset=["Transaction Date"])
print("after date droping",df_drop)
print("duplicate columns",df.duplicated().sum())
print("duplicated transaction",df["Transaction ID"].duplicated().sum())
print(df["Transaction Date"].nunique())
print(df["Transaction ID"].nunique())
print(df["Transaction ID"].value_counts())

check =(df["Quantity"]*df["Price Per Unit"]-df["Total Spent"]).abs()
print("check quantity fixing",(check >0.01).sum)

df.to_csv(r"C:/Users/DRISHTI/Downloads/cleaned_dirty_cafe_sales.csv",index=False)
print("saved")
