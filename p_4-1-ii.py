##4.1(ii)
import pandas as pd
data = [10,20,30,40,50]
series = pd.Series(data)

#convert to python list
python_list = series.tolist()

print("Converted list",python_list)
print("Type of Object",type(python_list))
