from brain_games.engine.utils import run_game
from brain_games.games.prime import is_prime

GAME_RULE = 'Answer "yes" if given number is prime. Otherwise answer "no".'


def main():

    run_game(
        rule=GAME_RULE,
        game_logic=is_prime
    )


if __name__ == '__main__':
    main()