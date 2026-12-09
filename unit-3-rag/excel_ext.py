import pandas as pd

path = "/Users/abhijain/Desktop/langchain/sample.pdf/students.xlsx"

#explore excel doc
print(dir(pd))

help(pd.read_excel)

print(pd.read_excel.__doc__)


sheets = pd.read_excel(path, sheet_name=None)

#Display all sheet names
print(sheets.keys())


#Display basic information about each sheet
for name, df in sheets.items():
    print("Sheet:", name)
    print("Rows and Columns:", df.shape)
    print("Column Names:", df.columns.tolist())


#Display the data of each sheet
for name, df in sheets.items():
    print("Sheet:", name)
    print(df)


#Display only the first 5 rows
for name, df in sheets.items():
    print("Sheet:", name)
    print(df.head())

