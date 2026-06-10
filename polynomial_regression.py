import matplotlib.pyplot as plt
import numpy as np

x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]                 # saat
y = [100, 90, 80, 70, 60, 55, 50, 60, 70, 80, 90, 100]      # saatlere göre araba hızları

my_model = np.poly1d(np.polyfit(x,y,3))                # polyfit fonksiyonu ile x ve y verilerine göre dereces3 olan bir polinom oluşturdu
                                                            # poly1d fonksiyonu oluşturulan denklemi fonksiyon gibi kullanmamızı sağlar
my_line = np.linspace(1,12,100)

plt.plot(my_line, my_model(my_line))
plt.scatter(x,y)                                            # dağılım grafiği
plt.show()