import random
import math


# Визначення функції Сфери
def sphere_function(x):
    return sum(xi ** 2 for xi in x)


# Hill Climbing
def hill_climbing(func, bounds, iterations=1000, epsilon=1e-6):
    # Генерація випадкової початкової точки
    current_solution = [random.uniform(b[0], b[1]) for b in bounds]
    current_value = func(current_solution)
    
    for _ in range(iterations):
        # Генеруємо сусідню точку
        neighbor = [current_solution[i] + random.uniform(-0.1, 0.1) for i in range(len(bounds))]
        # Обмежуємо сусіда в межах bounds
        neighbor = [max(min(neighbor[i], bounds[i][1]), bounds[i][0]) for i in range(len(bounds))]
        neighbor_value = func(neighbor)

        # Зупиняємося, якщо значення сусіда достатньо близьке до поточного
        if abs(current_value - neighbor_value) < epsilon:
            break
        
        # Якщо сусід кращий, оновлюємо поточне рішення
        if neighbor_value < current_value:
            current_solution, current_value = neighbor, neighbor_value
    
    return current_solution, current_value


# Random Local Search
def random_local_search(func, bounds, iterations=1000, epsilon=1e-6):
    # Генерація випадкової початкової точки
    best_solution = [random.uniform(b[0], b[1]) for b in bounds]
    best_value = func(best_solution)
    
    for _ in range(iterations):
        # Генеруємо випадкову точку в межах bounds
        candidate = [random.uniform(b[0], b[1]) for b in bounds]
        candidate_value = func(candidate)

        # Зупиняємося, якщо значення кандидата достатньо близьке до найкращого
        if abs(best_value - candidate_value) < epsilon:
            break
        
        # Якщо кандидат кращий, оновлюємо найкраще рішення
        if candidate_value < best_value:
            best_solution, best_value = candidate, candidate_value
    
    return best_solution, best_value


# Simulated Annealing
def simulated_annealing(func, bounds, iterations=1000, temp=1000, cooling_rate=0.95, epsilon=1e-6):
    # Генерація випадкової початкової точки
    current_solution = [random.uniform(b[0], b[1]) for b in bounds]
    current_value = func(current_solution)
    
    for _ in range(iterations):
        temp *= cooling_rate
        if temp < epsilon:
            break
        
        # Генеруємо сусідню точку
        neighbor = [current_solution[i] + random.uniform(-0.1, 0.1) for i in range(len(bounds))]
        # Обмежуємо сусіда в межах bounds
        neighbor = [max(min(neighbor[i], bounds[i][1]), bounds[i][0]) for i in range(len(bounds))]
        neighbor_value = func(neighbor)
        
        # Якщо сусід кращий або приймаємо його з ймовірністю
        if neighbor_value < current_value or random.uniform(0, 1) < math.exp((current_value - neighbor_value) / temp):
            current_solution, current_value = neighbor, neighbor_value
    
    return current_solution, current_value


def main() -> None:
    # Межі для функції
    bounds = [(-5, 5), (-5, 5)]

    # Виконання алгоритмів
    print("Hill Climbing:")
    hc_solution, hc_value = hill_climbing(sphere_function, bounds)
    print("Розв'язок:", hc_solution, "Значення:", hc_value)

    print("\nRandom Local Search:")
    rls_solution, rls_value = random_local_search(sphere_function, bounds)
    print("Розв'язок:", rls_solution, "Значення:", rls_value)

    print("\nSimulated Annealing:")
    sa_solution, sa_value = simulated_annealing(sphere_function, bounds)
    print("Розв'язок:", sa_solution, "Значення:", sa_value)
  
if __name__ == "__main__":
    main()
