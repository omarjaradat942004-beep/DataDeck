from ex0 import CreatureFactory, FlameFactory, AquaFactory

F1 = FlameFactory()
A1 = AquaFactory()


def single(factory: CreatureFactory) -> None:

    base = factory.create_base()
    print(base.describe())
    print(base.attack())

    evolved = factory.create_evolved()
    print(evolved.describe())
    print(evolved.attack())

    print("\n")


single(F1)
single(A1)


def both(factory1: CreatureFactory, factory2: CreatureFactory) -> None:

    base1 = factory1.create_base()
    base2 = factory2.create_base()

    print(base1.describe())
    print("vs.")
    print(base2.describe())
    print("fight!")
    print(base1.attack())
    print(base2.attack())


both(F1, A1)
