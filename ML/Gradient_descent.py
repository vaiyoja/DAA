# Gradient Descent Algorithm

x = 2.0
learning_rate = 0.1
precision = 0.000001
max_iterations = 10000

for i in range(max_iterations):
    gradient = 2 * (x + 3)
    new_x = x - learning_rate * gradient

    if abs(new_x - x) < precision:
        x = new_x
        break

    x = new_x

print("Minimum x:", round(x, 6))
print("Minimum y:", round((x + 3) ** 2, 10))
print("Iterations:", i + 1)

# Plot the function
x_values = np.linspace(-6, 3, 200)
y_values = (x_values + 3) ** 2

plt.plot(x_values, y_values)
plt.scatter(x, (x + 3) ** 2, color="red", label="Minimum")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Gradient Descent: y = (x + 3)^2")
plt.legend()
plt.grid()
plt.show()