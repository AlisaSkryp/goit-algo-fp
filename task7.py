import random
import matplotlib.pyplot as plt

analytical_probabilities = {
    2: 1/36, 3: 2/36, 4: 3/36, 5: 4/36, 6: 5/36, 7: 6/36,
    8: 5/36, 9: 4/36, 10: 3/36, 11: 2/36, 12: 1/36
}

def monte_carlo_dice_simulation(num_throws):
    sum_counts = {i: 0 for i in range(2, 12 + 1)}
    
    for _ in range(num_throws):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        current_sum = dice1 + dice2
        sum_counts[current_sum] += 1
        
    mc_probabilities = {key: (value / num_throws) * 100 for key, value in sum_counts.items()}
    return mc_probabilities

def display_results(mc_probs, num_throws):
    print(f"--- Результати симуляції Монте-Карло ({num_throws:,} кидків) ---")
    print(f"{'Сума':<6} | {'Монте-Карло (%)':<16} | {'Аналітична (%)':<15} | {'Різниця':<10}")
    print("-" * 58)
    
    sums = sorted(mc_probs.keys())
    for s in sums:
        mc_val = mc_probs[s]
        analyt_val = analytical_probabilities[s] * 100
        diff = abs(mc_val - analyt_val)
        print(f"{s:<6} | {mc_val:<16.2f} | {analyt_val:<15.2f} | {diff:<10.2f}")

def plot_results(mc_probs):
    sums = list(mc_probs.keys())
    mc_values = list(mc_probs.values())
    analyt_values = [analytical_probabilities[s] * 100 for s in sums]
    
    plt.figure(figsize=(10, 6))
    
    plt.bar([x - 0.2 for x in sums], mc_values, width=0.4, label='Монте-Карло', color='#1296F0', alpha=0.8)
    plt.bar([x + 0.2 for x in sums], analyt_values, width=0.4, label='Теоретична (Аналітична)', color='orange', alpha=0.8)
    
    plt.title('Порівняння ймовірностей сум: Монте-Карло vs Теорія')
    plt.xlabel('Сума чисел на кубиках')
    plt.ylabel('Ймовірність (%)')
    plt.xticks(sums)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.legend()
    plt.show()

if __name__ == "__main__":
    number_of_throws = 100_000
    monte_carlo_results = monte_carlo_dice_simulation(number_of_throws)
    
    display_results(monte_carlo_results, number_of_throws)
    
    plot_results(monte_carlo_results)