from abc import ABC


class ICollection(ABC):

    def __init__(self):
        pass



class abCollection(ICollection , ABC):

    def __init__(self):
        super().__init__()
        self._container = None

    def _setContainer(self , container):
        self._container = container

    def _getContainer(self):
        return self._container

    @property
    def container(self):
        return self._container