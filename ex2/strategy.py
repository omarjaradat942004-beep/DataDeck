from abc import ABC, abstractmethod
from ex0.creatures import Creature
from ex1.capabilities import HealCapability, TransformCapability


class BattleStrategy(ABC):

    @abstractmethod
    def act(self, creature: Creature) -> None:
        pass

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass


class NormalStrategy(BattleStrategy):

    def act(self, creature: Creature) -> None:
        if (not self.is_valid(creature)):
            raise InvalidStrategyError(creature, "NormalStrategy")
        print(creature.attack())

    def is_valid(self, creature: Creature) -> bool:
        if (isinstance(creature, Creature)):
            return (True)
        else:
            return (False)


class AggressiveStrategy(BattleStrategy):

    def act(self, creature: Creature) -> None:
        if (not isinstance(creature, TransformCapability)):
            raise InvalidStrategyError(creature, "AggressiveStrategy")
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())

    def is_valid(self, creature: Creature) -> bool:
        if (isinstance(creature, TransformCapability)):
            return (True)
        else:
            return (False)


class DefensiveStrategy(BattleStrategy):
    def act(self, creature: Creature) -> None:
        if (not isinstance(creature, HealCapability)):
            raise InvalidStrategyError(creature, "DefensiveStrategy")
        print(creature.attack())
        print(creature.heal())

    def is_valid(self, creature: Creature) -> bool:
        if (isinstance(creature, HealCapability)):
            return (True)
        else:
            return (False)


class InvalidStrategyError(Exception):
    def __init__(self, creature: Creature, strategy: str) -> None:
        message = (
            f"Battle error, aborting tournament: "
            f"Invalid Creature '{creature.name}' for this {strategy} strategy"
        )
        super().__init__(message)
