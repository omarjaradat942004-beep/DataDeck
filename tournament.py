from ex2 import (BattleStrategy, NormalStrategy, AggressiveStrategy,
                 DefensiveStrategy, InvalidStrategyError)
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex0 import CreatureFactory, FlameFactory, AquaFactory

tournament_0 = [(FlameFactory(), NormalStrategy()),
                (HealingCreatureFactory(), DefensiveStrategy())]

tournament_1 = [(FlameFactory(), AggressiveStrategy()),
                (HealingCreatureFactory(), DefensiveStrategy())]

tournament_2 = [(AquaFactory(), NormalStrategy()),
                (HealingCreatureFactory(), DefensiveStrategy()),
                (TransformCreatureFactory(), AggressiveStrategy())]


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    try:
        for index in range(len(opponents)):
            for index2 in range(index + 1, len(opponents)):
                factor, strat = opponents[index]
                factor2, strat2 = opponents[index2]
                creat = factor.create_base()
                creat2 = factor2.create_base()
                print("* Battle *")
                print(creat.describe())
                print("vs.")
                print(creat2.describe())
                print("now fight!")
                strat.act(creat)
                strat2.act(creat2)

    except InvalidStrategyError as e:
        print(e)


battle(tournament_2)
