from RPS_game import play, quincy, randy, another_bot  # Example bots
from RPS import player
import test_module  # To run unit tests

# Run game: play against different bots for 1000 games
print("Playing against Quincy:")
play(player, quincy, 1000, verbose=True)

print("\nPlaying against Randy:")
play(player, randy, 1000, verbose=True)

print("\nPlaying against Another Bot:")
play(player, another_bot, 1000, verbose=True)

# Uncomment to run tests automatically
test_module.test()
