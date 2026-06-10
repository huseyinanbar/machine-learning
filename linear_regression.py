import matplotlib.pyplot as plt
from scipy import stats

x = [5, 7, 2, 8, 12, 9, 19, 3, 6]                     # araba yaşı
y = [99, 86, 93, 87, 75, 101, 83, 112, 95]            # arabanın hızı
                                                      # aralarında ters doğrusal bir ilişki
#x = np.random.normal(19.0,1.0,250)
#qy = np.random.normal(7.0,2.0,250)

(a,b,r,p,std_err) = stats.linregress(x,y)               # a:slope, b:bias, r:korelasyon katsayısı, std_err:standart hata
                                                        # std_err:tutarlılığını kararlılığını ifade eder
                                                        # p:gözlemlenen sonuç tesadür mü değil mi (p>0.05 & p<0.05)
                                                        # p<0.05 ise ilişki anlamlıdır
                                                        # p değeri bize sonucun doğruluğunu değil anlamlı olup olmaması hakkında bilgi verir

print("a:", a)                                          # a nın (-) olması x ile y arasında ters orantı olduğunu söyler
print("b:", b)
print("p:", p)

def func(x):
    return a*x+b

my_model = list(map(func,x))
plt.scatter(x,y)
plt.plot(x,my_model)
plt.show()

