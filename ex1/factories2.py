from .capabilities import HealCapability, TransformCapability
from ex0.creatures import Creature
from ex0.factories import CreatureFactory


class Sproutling(Creature, HealCapability):

    def __init__(self) -> None:
        Creature.__init__(self, "Sproutling", "Grass")

    def attack(self) -> str:
        return ("Sproutling uses Vine Whip!")

    def heal(self) -> str:
        return ("Sproutling heals itself for a small amount")


class Bloomelle(Creature, HealCapability):

    def __init__(self) -> None:
        Creature.__init__(self, "Bloomelle", "Grass/Fairy")

    def attack(self) -> str:
        return ("Bloomelle uses Petal Dance!")

    def heal(self) -> str:
        return ("Bloomelle heals itself and others for a large amount")


class Shiftling(Creature, TransformCapability):

    def __init__(self) -> None:
        Creature.__init__(self, "Shiftling", "Normal")
        self.switch: bool = False

    def attack(self) -> str:
        if (not self.switch):
            return ("Shiftling attacks normally.")
        else:
            return ("Shiftling performs a boosted strike!")

    def transform(self) -> str:
        self.switch = True
        return ("Shiftling shifts into a sharper form!")

    def revert(self) -> str:
        self.switch = False
        return ("Shiftling returns to normal.")


class Morphagon(Creature, TransformCapability):

    def __init__(self) -> None:
        Creature.__init__(self, "Morphagon", "Normal/Dragon")
        self.switch: bool = False

    def attack(self) -> str:
        if (not self.switch):
            return ("Morphagon attacks normally.")
        else:
            return ("Morphagon unleashes a devastating morph strike!")

    def transform(self) -> str:
        self.switch = True
        return ("Morphagon morphs into a dragonic battle form!")

    def revert(self) -> str:
        self.switch = False
        return ("Morphagon stabilizes its form.")


class HealingCreatureFactory(CreatureFactory):

    def create_base(self) -> Sproutling:
        return (Sproutling())

    def create_evolved(self) -> Bloomelle:
        return (Bloomelle())


class TransformCreatureFactory(CreatureFactory):

    def create_base(self) -> Shiftling:
        return (Shiftling())

    def create_evolved(self) -> Morphagon:
        return (Morphagon())
