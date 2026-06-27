from cg.game import battle_start, battle_select, battle_finish
from cg.api import to_observation_class, OptionType

# Load deck
with open("deck.csv") as f:
    deck = [int(x.strip()) for x in f.readlines()]

obs, _ = battle_start(deck, deck)

step = 0

while obs is not None:

    obs_obj = to_observation_class(obs)

    if obs_obj.select is not None:

        me = obs_obj.current.players[obs_obj.current.yourIndex]

        # Check if any PLAY options exist
        play_options = [
            option for option in obs_obj.select.option
            if option.type == OptionType.PLAY
        ]

        if play_options:

            print("\n" + "=" * 70)
            print("STEP", step)
            print("=" * 70)

            print("\nTURN")
            print(obs_obj.current.turn)

            print("\nACTIVE")
            if me.active:
                print(me.active[0])
            else:
                print("None")

            print("\nBENCH")
            if me.bench:
                for i, pokemon in enumerate(me.bench):
                    print(i, pokemon)
            else:
                print("Empty")

            print("\nHAND")
            for i, card in enumerate(me.hand):
                print(i, card)

            print("\nPLAY OPTIONS")
            for option in play_options:
                print(option)

            print("\nALL OPTIONS")
            for i, option in enumerate(obs_obj.select.option):
                print(i, option)

            input("\nPress ENTER to continue...")

    # Continue with a simple baseline action
    if obs_obj.select is None:
        action = deck
    else:
        if len(obs_obj.select.option) == 0:
            action = []
        else:
            action = [0]

    obs = battle_select(action)
    step += 1

battle_finish()