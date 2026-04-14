from abc import ABC, abstractmethod

class IHero(ABC):

    @abstractmethod
    def take_hit(self, damage): pass

    @abstractmethod
    def hit(self, monster): pass

    @abstractmethod
    def gain_experience(self, xp): pass

    @abstractmethod
    def heal(self): pass

    @abstractmethod
    def is_dead(self): pass