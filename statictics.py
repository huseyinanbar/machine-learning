import numpy as np
from scipy import stats

speed = [100,93,56,35,98,78,76,93,113,85,93,135,76,45]

result1 = np.mean(speed)                                    # ortalama değer
result2 = np.median(speed)                                  # medyan
result3 = stats.mode(speed)                                 # mod

result4 = np.std(speed)                                     # standart sapma

print(result1)
print(result2)
print(result3)

print(result4)