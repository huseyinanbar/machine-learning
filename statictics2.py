import numpy as np

notes = [20,46,34,89,56,90,34,12,65,86,83,39]

print(f"avarage:{np.mean(notes)}")
print(f"1. çeyrek(Q1):{np.percentile(notes,25)}")       # öğrencilerin %25' i 34' e eşit veya altında not almış
print(f"2. çeyrek(Q2):{np.percentile(notes,50)}")       # öğrencilerin %50' si 51' e eşit veya altında not almış
print(f"3. çeyrek(Q3):{np.percentile(notes,75)}")       # öğrencilerin %75' i 83' e eşit veya altında not almış

