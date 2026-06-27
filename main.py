import os

from cg.api import to_observation_class
from scoring import score_option


def read_deck_csv():
    paths = [
        "deck.csv",
        "/kaggle_simulations/agent/deck.csv",
    ]

    for path in paths:
        if os.path.exists(path):
            with open(path, "r") as f:
                return [int(x.strip()) for x in f.readlines() if x.strip()]

    raise FileNotFoundError("deck.csv not found")


def agent(obs_dict):

    # Initial deck selection
    if obs_dict.get("select") is None:
        return read_deck_csv()

    # Convert observation dictionary
    obs = to_observation_class(obs_dict)

    select = obs.select

    if select is None:
        return []

    options = select.option

    if len(options) == 0:
        return []

    max_count = select.maxCount

    me = obs.current.players[obs.current.yourIndex]

    scored_options = []

    print("\n==============================")
    print("OPTIONS")

    for i, option in enumerate(options):

        score = score_option(option, me)

        attack = getattr(option, "attackId", None)
        card = getattr(option, "cardId", None)

        print(
            f"[{i}] "
            f"type={option.type} "
            f"attack={attack} "
            f"card={card} "
            f"score={score}"
        )

        scored_options.append((score, i))

    scored_options.sort(reverse=True)

    print("\nSORTED")
    print(scored_options)

    chosen = [idx for score, idx in scored_options[:max_count]]

    print("CHOSEN")
    print(chosen)

    return chosen