from abc import ABC, abstractmethod

from libs.JobQueue.JobQueue import IJobQueue
from libs.Thread.abThreading import abThreading


class IProc(ABC):

    pass


class abThreadProc(IProc , abThreading , ABC):


    def __init__(self , name , job_queue : IJobQueue):

        abThreading.__init__(self)

        self._name = name
        self._job_queue = job_queue

    def _jobQueue(self):
        return self._job_queue

    @property
    def Name(self):
        return self._name



    @abstractmethod
    def HandleThread(self):
        print("abThreading ")
        pass

