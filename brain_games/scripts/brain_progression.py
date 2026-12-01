from brain_games.engine.utils import run_game
from brain_games.games.progression import check_progression

GAME_RULE = 'What number is missing in the progression?'


def main():

    run_game(
        rule=GAME_RULE,
        game_logic=check_progression
    )


if __name__ == '__main__':
    main()