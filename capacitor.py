from ex1 import HealingCreatureFactory, TransformCreatureFactory

H1 = HealingCreatureFactory()
print("Testing Creature with healing capability\nbase:")
healer1 = H1.create_base()
print(healer1.describe())
print(healer1.attack())
print(healer1.heal())

print("evolved:")


healer2 = H1.create_evolved()
print(healer2.describe())
print(healer2.attack())
print(healer2.heal())

print()
T1 = TransformCreatureFactory()
print("Testing Creature with transform capability\nbase:")
trans1 = T1.create_base()
print(trans1.describe())
print(trans1.attack())
print(trans1.transform())
print(trans1.attack())
print(trans1.revert())

print("evolved:")

trans2 = T1.create_evolved()
print(trans2.describe())
print(trans2.attack())
print(trans2.transform())
print(trans2.attack())
print(trans2.revert())
