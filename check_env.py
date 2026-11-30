import sys
import numpy as np
import pandas as pd
import matplotlib

print("Environment Check")
print("-----------------")

print("Python Environment:", sys.prefix)
print("NumPy Version:", np.__version__)
print("Pandas Version:", pd.__version__)
print("Matplotlib Version:", matplotlib.__version__)