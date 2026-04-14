from abc import ABC, abstractmethod

class IMonster(ABC):

    @abstractmethod
    def damage(self): pass

    @abstractmethod
    def experience(self): pass

    @abstractmethod
    def armor(self): pass

    @abstractmethod
    def hit(self, hero): pass

    @abstractmethod
    def take_hit(self, weapon): pass

    @abstractmethod
    def is_dead(self): pass