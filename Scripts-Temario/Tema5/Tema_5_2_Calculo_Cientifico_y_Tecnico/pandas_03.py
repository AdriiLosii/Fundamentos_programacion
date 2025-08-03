import pandas as pd
from math import log
s = pd.Series([1, 2, 3, 4])
print(s*2,s%2)
print(s.apply(log))

S = pd.Series(['a', 'b', 'c'])
print(S*5)