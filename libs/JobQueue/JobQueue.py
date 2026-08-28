import threading
from abc import ABC, abstractmethod

from libs.Collections.cQueue import cQueue


class IJobQueue(ABC):

    @abstractmethod
    def Pop(self): ...

    @abstractmethod
    def Put(self, value): ...

    @abstractmethod
    def Peek(self): ...

    @abstractmethod
    def IsEmpty(self): ...

    @abstractmethod
    def Clear(self): ...

    @abstractmethod
    def PopWithLock(self): ...

    @abstractmethod
    def PutWithLock(self, value): ...

    @abstractmethod
    def PeekWithLock(self): ...

    @abstractmethod
    def IsEmptyWithLock(self): ...

    @abstractmethod
    def ClearWithLock(self): ...

    pass

class JobQueue(IJobQueue , ):

    def __init__(self) :
        self._container = cQueue()
        self._lock = threading.Lock()

    def Pop(self):
        return self._container.Pop()
        pass

    def Put(self, value):
        self._container.Add(value)
        pass

    def Peek(self):
        return self._container.Peek()
        pass

    def IsEmpty(self):
        return self._container.IsEmpty()
        pass

    def Clear(self):
        self._container.Clear()
        pass

    def PopWithLock(self):
        with self._lock:
            return self._container.Pop()

    def PutWithLock(self, value):
        with self._lock:
            self._container.Add(value)

    def PeekWithLock(self):
        with self._lock:
            return self._container.Peek()

    def IsEmptyWithLock(self):
        with self._lock:
            return self._container.IsEmpty()

    def ClearWithLock(self):
        with self._lock:
            self._container.Clear()

