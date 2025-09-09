import random

def play_round():
    """
    Simulates one round of the game and returns whether the player won.
    """
    # 1. Flip a coin
    coin_flip = random.choice(['Heads', 'Tails'])

    # 2. Roll three dice
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    dice3 = random.randint(1, 6)

    # 3. Check for winning conditions
    # - Coin is Heads
    # - Dice 1 is even
    # - Dice 2 is odd
    # - Dice 3 is between 2 and 4 (inclusive)
    if (coin_flip == 'Heads' and
        dice1 % 2 == 0 and
        dice2 % 2 != 0 and
        2 <= dice3 <= 4):
        return True

    return False

def run_simulation():
    """
    Runs the game simulation a random number of times and calculates the experimental probability.
    """
    num_trials = random.randint(100, 1000)
    wins = 0

    for _ in range(num_trials):
        if play_round():
            wins += 1

    if num_trials > 0:
        experimental_prob = (wins / num_trials) * 100
        print(f"Number of trials: {num_trials}")
        print(f"Number of wins: {wins}")
        print(f"Experimental probability of winning: {experimental_prob:.2f}%")
    else:
        print("No trials were run.")

if __name__ == "__main__":
    run_simulation()
