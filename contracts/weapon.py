from abc import ABC, abstractmethod

class IWeapon(ABC):

    @abstractmethod
    def armor_penetration(self): pass

    @abstractmethod
    def level_up(self): pass