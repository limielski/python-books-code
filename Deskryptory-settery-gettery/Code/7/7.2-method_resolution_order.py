class LivingThing:
    pass


class Fighter(LivingThing):
    pass


class Mage(LivingThing):
    pass


class BattleMage(Fighter, Mage):
    pass


for cls in BattleMage.__mro__:
    print(cls.__name__)
# BattleMage, Fighter, Mage, LivingThing, object
