import matplotlib.pyplot as plt

x0 = int(input('X0:'))
x = []
y = []
for i in range(100):
    y.append(i)
    x.append(x0)
    print(i, ":", x0)
    x0 = x0 + 3

plt.plot(x, y, color="pink")
plt.title("Sistema dinámico: x_i+1 = x_i + 3")
plt.xlabel("Xi+3")
plt.ylabel("i")
plt.grid(True)
