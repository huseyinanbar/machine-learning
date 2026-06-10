import numpy as np

speed = [29,30,33,27,35,28]
speed1= [20,50,70,10,80,60]

print(f"ortalama hız:{np.mean(speed1)}")
print(f"popülasyon standart sapma:{np.std(speed1,ddof=0)}")     # tüm popülasyonun standart sapması
print(f"örneklem standart sapma:{np.std(speed1,ddof=1)}")       # popülasyonun belli bir bölümünün standart sapması

"""
varyans: standart sapmanın karesidir
"""

print(f"popülasyon standart sapma:{np.var(speed1,ddof=0)}")
print(f"örneklem standart sapma:{np.var(speed1,ddof=1)}")