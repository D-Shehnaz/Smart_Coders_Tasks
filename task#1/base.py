from abc import ABC, abstractmethod


class DataStructure(ABC):

    @abstractmethod
    def size(self):
        pass

    @abstractmethod
    def is_empty(self):
        pass

    @abstractmethod
    def __iter__(self):
        pass