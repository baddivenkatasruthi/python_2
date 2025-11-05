import numpy as np
import pandas as pd
data=pd.Series([1,np.nan,2,None,3],index=list('abcde''))
print(data)
print(data.fillna(method='ffill'))


import numpy as np
import pandas as pd
df=pd.DataFrame([[1,np.nan,2],
[2,3,5],
[np.nan,4,6]])
print(df)
print(df.fillna(method='fill',axis=1))

import numpy as np
import pandas as pd
df=pd.DataFrame([[1.0,np.nan,2.0,np.nan],
[2.0,3.0,5.0,np.nan],
[np.nan,4.0,6.0,np.nan]
[np.nan,8.0,np.nan,np.nan]
[np.nan,np.nan.np.nan,np.nan]])
print(df.fillna(999)
