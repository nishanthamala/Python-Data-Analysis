#Importing Package

import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')


ds = pd.read_csv("emp.csv")

#Class for Data Details
        
class DataShow():
    def __init__(self):
        print(ds.columns)
        print("Data Shape",ds.shape)
        print("--------------------------------------------------------------------------------")

    def Sample(self):
        print(ds.head(2).to_string())

    def Dtypes(self):
        print(ds.dtypes)

    def F_Null(self):
        print(ds.isnull().sum())

    def F_Duplicates(self):
        print(ds.duplicated().sum())

    def S_F_Duplicates(self,d_col_name):
        self.d_col_name = d_col_name
        print(ds[f"{d_col_name}"].duplicated().sum())
            
        
#Class for Data Filteration

class DataFilter(DataShow):
    
    
    def ColF(self,col_name):
        self.col_name = col_name
        
        print(ds[f"{self.col_name}"])
    def Values(self,col_name2):
        self.col_name2 = col_name2
        print(ds[f"{self.col_name2}"].value_counts())

#Class for Manupulation

class DataManupulation(DataShow):

    def del_duplicate(self,col_name3):
        global ds
        self.col_name3 = col_name3
        ds = ds.drop_duplicates(subset = [f"{col_name3}"])

    def fill_null(self,col_name6):
        self.col_name6 = col_name6
        global ds
        ds[f"{col_name6}"] = pd.to_numeric(ds[f"{col_name6}"], errors='coerce')
        mean_val = ds[f"{col_name6}"].mean()
        ds[f"{col_name6}"] = ds[f"{col_name6}"].fillna(mean_val)

    def F_Duplicates(self):
        print(ds.duplicated().sum())
    
    def S_F_Duplicates(self,d_col_name):
        self.d_col_name = d_col_name
        print(ds[f"{d_col_name}"].duplicated().sum())
                    
    def null(self,col_name4):
        self.col_name4 = col_name4
        print(ds[f"{col_name4}"].isnull().sum())

    def Sort(self,col_name5):
        self.col_name5 = col_name5
        global ds
        ds = ds.sort_values(by=[f"{col_name5}"],ascending = True).reset_index(drop=True)
       
    
        

#Objects for Classes

df = DataManupulation()
df.del_duplicate("Employee_ID")
#df.F_Duplicates()
#df.S_F_Duplicates("Employee_ID")

df.Sort("Employee_ID")
df.null("Age")
df.fill_null("Age")
df.null("Age")