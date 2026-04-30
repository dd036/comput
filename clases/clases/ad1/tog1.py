import numpy as np
import sympy as sym #para poder usar x como un símbolo para los cálculos
import matplotlib.pyplot as plt

xi = np.array(
    [287.9405, 250.2759, 180.8937, 120.7625, 81.1155, 72.5253, 72.5253, 77.8116,
    99.6174, 126.7095, 145.2114, 178.9114, 143.8899, 116.7978, 81.1155, 55.3450,
    43.4509, 47.4156, 53.3626, 56.6665, 36.8431, 13.0549, 6.4470, 1.8216,
    10.4117, 22.9666, 58.6489, 88.3841, 116.1370, 125.3880, 133.9781, 145.2114,
    157.7663, 165.6957, 167.6781, 173.6251, 188.1623, 202.6995, 226.4877, 276.0464,
    301.1562, 332.8738, 369.2168, 369.8776, 395.6481, 411.5069, 439.2598, 465.6911,
    497.4087, 540.3596, 558.8615, 572.0771, 581.3281, 589.9183, 600.4908, 603.7947,
    640.7985, 680.4455, 727.3611, 780.8845, 813.9236, 834.4079, 829.1216, 817.2276,
    799.3864, 785.5100, 768.3296, 775.5982, 778.2414, 805.3335, 846.3020, 862.8216,
    849.6059, 838.3726, 816.5668, 804.6727, 783.5276, 775.5982, 763.0434, 727.3611,
    702.2513, 666.5691, 642.7809, 632.2084, 665.2475, 694.9827, 724.0572, 732.6474,
    719.4317, 702.9121, 663.9259, 622.9574, 563.4870, 539.0380, 518.5537, 513.2675,
    495.4263, 459.0833, 416.7932, 391.6834, 362.6090, 328.9091, 300.4954, 296.5307]
)
pi = np.array([
    150.9106, 129.5445, 103.9052, 94.6466, 108.1784, 123.8469, 147.3496, 162.3058,
    180.8231, 194.3550, 202.1892, 212.1600, 242.7847, 267.7118, 315.4294, 383.8008,
    447.8991, 510.5729, 541.9098, 559.0027, 591.7640, 637.3450, 682.2137, 714.9751,
    761.9804, 765.5414, 760.5560, 744.1754, 716.3995, 709.2774, 719.9605, 731.3557,
    747.0242, 755.5706, 796.8784, 866.6742, 917.9528, 954.9873, 952.8507, 937.8945,
    927.9236, 912.9674, 899.4355, 899.4355, 909.4064, 927.9236, 950.7141, 966.3826,
    986.3243, 999.8561, 976.3534, 958.5483, 927.9236, 903.7087, 878.7817, 867.3864,
    870.2352, 875.2206, 883.7671, 886.6159, 883.7671, 880.9183, 841.7471, 792.6051,
    742.0388, 709.2774, 668.6819, 628.7985, 612.4179, 610.9935, 604.5837, 591.0518,
    554.7295, 522.6804, 493.4800, 478.5238, 461.4309, 438.6404, 375.9666, 299.0487,
    261.3020, 226.4041, 203.6136, 196.4916, 176.5499, 156.6082, 125.9835, 93.9344,
    82.5391, 74.7049, 76.1293, 84.6757, 101.0564, 113.1639, 133.1055, 143.7886,
    142.3642, 138.8031, 138.8031, 138.0909, 138.8031, 145.2130, 148.7740, 157.3204
])
#Definimos la función que nos crea el polinomio de Lagrange (exactamente igual que la de clase)
def Lagrange(xi,pi):
    n=len(xi)
    x=sym.Symbol('x')
    polinomio = 0
    for i in range(0,n,1):
        producto=1
        for j in range(0,n,1):
            if i != j:
                producto=producto* ((x-xi[j])/(xi[i]-(xi[j])))
        polinomio = polinomio + producto*pi[i]
    return polinomio

tamano=8 #definimos el tamaño del tramo de interpolación

"""for i in range (tamano):
    t[i]=i #rellenamos t tal que t=[1,2,3,4...]"""


#tramos=int(len(xi)/tamaño) #para recorrer el bucle el número de tramos necesarios

for i in range(0,len(xi),tamano-1):
    xt = xi[i:i+tamano]
    yt = pi[i:i+tamano]
    t = np.zeros_like(xt,dtype = float)
    for j in range(len(xt)):
        t[j]=j
    pol_lx = Lagrange(t, xt)
    pol_lex = pol_lx.expand()

    pol_ly = Lagrange(t, yt)
    pol_ley = pol_ly.expand()

    x = sym.Symbol('x')
    px = sym.lambdify(x, pol_lex)  # que lo pase a una función de lambda
    py = sym.lambdify(x, pol_ley)
    # print(px)
    tin = np.linspace(0, len(t) - 1, 100)
    pfinalx = px(tin)
    pfinaly = py(tin)

    plt.plot(xt, yt, 'o')
    plt.plot(pfinalx, pfinaly)
plt.plot(xt, yt, 'o')
plt.show()

"""for i in range(0,len(xi)):
    for j in range(len(t),len(t)-1):
        xt[j]=xi[tamaño+j] #sigue una serie tal que 8n. El +j es para recorrer todos los puntos de la serie
        yt[j]=pi[tamaño+j]

        #aplicamos Lagrange 2 veces
        pol_lx=Lagrange(t,xt)
        pol_lex=pol_lx.expand()

        pol_ly=Lagrange(t,yt)
        pol_ley=pol_ly.expand()

        x= sym.Symbol('x')
        px=sym.lambdify(x, pol_lex) #que lo pase a una función de lambda
        py=sym.lambdify(x, pol_ley)
        #print(px)


        a=np.min(t)
        b=np.max(t)
        tin=np.linspace(0,len(t)-1,100)
        pfinalx=px(tin)
        pfinaly=py(tin)


        plt.plot(xt,yt,'o')
        plt.plot(pfinalx,pfinaly)
plt.plot(xt,yt,'o')
plt.show()"""
