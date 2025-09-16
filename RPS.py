import random
from collections import Counter

def player(prev_play, opponent_history=[]):
    # Save opponent history
    if prev_play:
        opponent_history.append(prev_play)

    # Basic strategy: Counter opponent's most frequent move
    if opponent_history:
        counts = Counter(opponent_history)
        most_common = counts.most_common(1)[0][0]

        # Choose a move that beats opponent's most common
        if most_common == "R":
            return "P"  # Paper beats Rock
        elif most_common == "P":
            return "S"  # Scissors beats Paper
        else:
            return "R"  # Rock beats Scissors
    else:
        # First move: random choice
        return random.choice(["R", "P", "S"])
